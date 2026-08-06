from django.urls import path

from .views import HomeView
from pages.apps import PagesConfig

app_name = PagesConfig.name


urlpatterns = [
    path("", HomeView.as_view(), name='home'),
    ]
