from django.urls import path

from users.views import RegisterView, UserView, UserUpdateView
from users.apps import UsersConfig


app_name = UsersConfig.name


urlpatterns = [
    path("register", RegisterView.as_view(), name='register'),
    path("profile", UserView.as_view(), name='profile'),
    path('update', UserUpdateView.as_view(), name='update'),
    ]
