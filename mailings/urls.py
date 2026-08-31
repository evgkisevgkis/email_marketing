from django.urls import path

from mailings.views import *
from mailings.apps import MailingsConfig


app_name = MailingsConfig.name


urlpatterns = [
    path("", MailingsListView.as_view(), name='mailings'),
    path("<int:pk>", MailingsDetailView.as_view(), name='mailings-detail'),
    path("create", MailingsCreateView.as_view(), name='mailings-create'),
    path("update/<int:pk>", MailingsUpdateView.as_view(), name='mailings-update'),
    path("delete/<int:pk>", MailingsDeleteView.as_view(), name='mailings-delete'),
    path("clients", ClientsListView.as_view(), name='clients'),
    path("clients/<int:pk>", ClientsDetailView.as_view(), name='clients-detail'),
    path("clients/create", ClientsCreateView.as_view(), name='clients-create'),
    path("clints/update/<int:pk>", ClientsUpdateView.as_view(), name='clients-update'),
    path("clients/delete/<int:pk>", ClientsDeleteView.as_view(), name='clients-delete'),
    path("messages", MessagesListView.as_view(), name='messages'),
    path("messages/<int:pk>", MessagesDetailView.as_view(), name='messages-detail'),
    path("messages/create", MessagesCreateView.as_view(), name='messages-create'),
    path("messages/update/<int:pk>", MessagesUpdateView.as_view(), name='messages-update'),
    path("messages/delete/<int:pk>", MessagesDeleteView.as_view(), name='messages-delete'),
    path("tries", TriesListView.as_view(), name='tries'),
    path("tries/<int:pk>", TriesDetailView.as_view(), name='tries-detail'),
    ]
