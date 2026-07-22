from django.shortcuts import render
from django.urls import reverse_lazy
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, View, CreateView, UpdateView, DeleteView
from .models import Recipient
from .forms import RecipientsForm
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect
from django.core.exceptions import PermissionDenied


class RecipientListView(LoginRequiredMixin, ListView):
    model = Recipient
    template_name = 'recipient/recipient_list.html'
    context_object_name = 'recipient_list'

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Managers').exists():
            queryset = Recipient.objects.all()
        else:
            queryset = Recipient.objects.filter(owner=self.request.user)

        return queryset


class RecipientCreateView(LoginRequiredMixin, CreateView):
    model = Recipient
    form_class = RecipientsForm
    template_name = 'recipient/recipient_form.html'
    success_url = reverse_lazy('core:home')

    def form_valid(self, form):
        form.instance.owner = self.request.user
        return super().form_valid(form)


class RecipientUpdateView(LoginRequiredMixin, UpdateView):
    model = Recipient
    form_class = RecipientsForm
    template_name = 'recipient/recipient_form.html'
    success_url = reverse_lazy('recipient:list')

    def form_valid(self, form):
        mailing = form.save(commit=False)
        mailing.save()
        selected_ids = self.request.POST.getlist('recipients')
        mailing.recipients.set(selected_ids)
        return super().form_valid(form)

    def get_object(self, queryset=None):
        obj = super().get_object(queryset)
        if obj.owner != self.request.user:
            raise PermissionDenied("Вы не можете редактировать этого получателя.")
        return obj

class RecipientDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        recipient = get_object_or_404(Recipient, pk=pk)
        # Проверка прав: менеджер или владелец
        if not recipient.owner == request.user:
            messages.error(request, 'У вас нет прав на удаление этого получателя.')
            return redirect('mailing:list')
        recipient.delete()
        messages.success(request, 'Получатель успешно удалён.')
        return redirect('recipient:list')

