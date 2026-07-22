from django.shortcuts import render
from .models import History
from django.views.generic import ListView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from .models import History


class HistoryListView(LoginRequiredMixin, ListView):
    model = History
    template_name = 'history/history_list.html'
    context_object_name = 'history'

    def get_queryset(self):
        user = self.request.user
        if user.groups.filter(name='Managers').exists():
            return History.objects.all()
        return History.objects.filter(mailing__owner=user)

class HistoryDetailView(LoginRequiredMixin, DetailView):
    model = History
    template_name = 'history/history_detail.html'
    context_object_name = 'history'
