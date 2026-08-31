from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, ListView, DeleteView
from mailings.models import MailingSettings, MessageText, Client, MailingTry
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from .forms import *


class OwnerMixin(UserPassesTestMixin):

    def test_func(self):
        instance = self.get_object()
        return self.request.user == instance.creator


class MailingsListView(LoginRequiredMixin, ListView):
    model = MailingSettings

    def get_queryset(self):
        user = self.request.user
        return self.model.objects.filter(creator=user)


class MailingsDetailView(OwnerMixin, DetailView):
    model = MailingSettings


class MailingsCreateView(LoginRequiredMixin, CreateView):
    model = MailingSettings
    form_class = MailingSettingsForm
    success_url = reverse_lazy('mailings:mailings')

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form)


class MailingsUpdateView(OwnerMixin, UpdateView):
    model = MailingSettings
    form_class = MailingSettingsForm
    success_url = reverse_lazy('mailings:mailings')


class MailingsDeleteView(OwnerMixin, DeleteView):
    model = MailingSettings
    success_url = reverse_lazy('mailings:mailings')


class ClientsListView(LoginRequiredMixin, ListView):
    model = Client

    def get_queryset(self):
        user = self.request.user
        return self.model.objects.filter(creator=user)


class ClientsDetailView(OwnerMixin, DetailView):
    model = Client


class ClientsCreateView(LoginRequiredMixin, CreateView):
    model = Client
    form_class = ClientForm
    success_url = reverse_lazy('mailings:clients')

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form)


class ClientsUpdateView(OwnerMixin, UpdateView):
    model = Client
    form_class = ClientForm
    success_url = reverse_lazy('mailings:clients')


class ClientsDeleteView(OwnerMixin, DeleteView):
    model = Client
    success_url = reverse_lazy('mailings:clients')


class MessagesListView(LoginRequiredMixin, ListView):
    model = MessageText

    def get_queryset(self):
        user = self.request.user
        return self.model.objects.filter(creator=user)


class MessagesDetailView(OwnerMixin, DetailView):
    model = MessageText


class MessagesCreateView(LoginRequiredMixin, CreateView):
    model = MessageText
    form_class = MessageForm
    success_url = reverse_lazy('mailings:messages')

    def form_valid(self, form):
        form.instance.creator = self.request.user
        return super().form_valid(form)


class MessagesUpdateView(OwnerMixin, UpdateView):
    model = MessageText
    form_class = MessageForm
    success_url = reverse_lazy('mailings:messages')


class MessagesDeleteView(OwnerMixin, DeleteView):
    model = MessageText
    success_url = reverse_lazy('mailings:messages')


class TriesListView(LoginRequiredMixin, ListView):
    model = MailingTry


class TriesDetailView(OwnerMixin, DetailView):
    model = MailingTry

