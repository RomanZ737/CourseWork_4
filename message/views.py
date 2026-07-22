from django.shortcuts import render
from django.urls import reverse_lazy
from .models import Message
from .forms import MessageForm
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import ListView, View, CreateView, UpdateView, DeleteView
from django.shortcuts import get_object_or_404, redirect
from django.contrib import messages
from django.views.decorators.cache import cache_page
from django.utils.decorators import method_decorator


@method_decorator(cache_page(60 * 15), name='dispatch')
class MessageListView(LoginRequiredMixin, ListView):
    model = Message
    template_name = 'message/message_list.html'
    context_object_name = 'message_list'

    def get_queryset(self):
        return Message.objects.all()


class MessageCreateView(LoginRequiredMixin, CreateView):
    model = Message
    form_class = MessageForm
    template_name = 'message/message_form.html'
    success_url = reverse_lazy('message:list')


class MessageUpdateView(LoginRequiredMixin, UpdateView):
    model = Message
    form_class = MessageForm
    template_name = 'message/message_form.html'
    success_url = reverse_lazy('message:list')


class MessageDeleteView(LoginRequiredMixin, View):
    def post(self, request, pk):
        message = get_object_or_404(Message, pk=pk)
        message.delete()
        messages.success(request, 'Сообщение успешно удалено.')
        return redirect('message:list')
