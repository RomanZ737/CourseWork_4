from django.urls import path
from .views import HomeView


app_name = 'core'

urlpatterns = [
    path('', HomeView.as_view(template_name='core/home.html'), name='home'),
    # path('users/logout/', CustomLogoutView.as_view(next_page='/'), name='logout'),
    # path('users/register/', RegisterView.as_view(), name='register'),
    # path('users/update/', UserUpdateView.as_view(), name='user_update'),
]