from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView,UpdateView
from django.contrib.auth import get_user_model

from users.forms import UserRegisterForm, UserProfileForm


class RegisterView(CreateView):
    model = get_user_model
    form_class = UserRegisterForm
    success_url = reverse_lazy('pages:home')
    template_name = 'users/user_form.html'


class UserView(DetailView):
    model = get_user_model

    def get_object(self, queryset=None):
        return self.request.user


class UserUpdateView(UpdateView):
    model = get_user_model

    form_class = UserProfileForm
    template_name = 'users/user_form.html'
    success_url = reverse_lazy('users:profile')

    def get_object(self, queryset=None):
        return self.request.user

