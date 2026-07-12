from django.urls import path
from .views import HistoryListView, HistoryDetailView

app_name = 'history'

urlpatterns = [
    path('list/', HistoryListView.as_view(), name='list'),
    path('<int:pk>/detail', HistoryDetailView.as_view(), name='detail'),
    ]