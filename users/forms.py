from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from django.forms import ModelForm


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        fields = ('email', 'password1', 'password2', 'name', 'lastname', 'phone')


class UserProfileForm(ModelForm):
    class Meta:
        model = get_user_model()
        fields = ('email', 'name', 'lastname', 'phone')
