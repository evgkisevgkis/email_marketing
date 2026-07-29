from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin

from users.forms import UserRegisterForm, UserProfileForm

CustomUser = get_user_model()


class CustomUserAdmin(UserAdmin):
    add_form = UserRegisterForm
    form = UserProfileForm
    model = CustomUser
    list_display = ('email', 'name', 'lastname', 'phone', 'is_active', 'is_staff')

admin.site.register(CustomUser, CustomUserAdmin)
