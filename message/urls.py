from django.urls import path
from .views import (
    MessageListView,
    MessageCreateView,
    MessageUpdateView,
    MessageDeleteView
)

app_name = 'message'

urlpatterns = [

path('list/', MessageListView.as_view(), name='list'),
path('create/', MessageCreateView.as_view(), name='create'),
path('<int:pk>/update', MessageUpdateView.as_view(), name='update'),
path('<int:pk>/delete', MessageDeleteView.as_view(), name='delete'),

]