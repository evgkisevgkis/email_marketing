from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm, UserChangeForm


class UserRegisterForm(UserCreationForm):
    class Meta:
        model = get_user_model
        fields = ('email', 'password1', 'password2', 'name', 'lastname')


class UserProfileForm(UserChangeForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['password'].widget = HiddenInput()
    class Meta:
        model = User
        fields = ('email', 'name', 'lastname', 'phone')
