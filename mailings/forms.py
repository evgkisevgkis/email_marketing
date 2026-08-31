from django.contrib.auth import get_user_model
from django.forms import ModelForm, CheckboxSelectMultiple, RadioSelect, SplitDateTimeWidget
from .models import *


class MailingSettingsForm(ModelForm):
    class Meta:
        model = MailingSettings
        fields = ('name', 'begin', 'end', 'period', 'message', 'clients')
        widgets = {
            'clients': CheckboxSelectMultiple(),
            'period': RadioSelect(),
            'begin': SplitDateTimeWidget(
                date_attrs={'type': 'date'},
                time_attrs={'type': 'time'}
            ),
            'end': SplitDateTimeWidget(
                date_attrs={'type': 'date'},
                time_attrs={'type': 'time'}
            )
        }


class ClientForm(ModelForm):
    class Meta:
        model = Client
        fields = ('email', 'name', 'lastname', 'comment')


class MessageForm(ModelForm):
    class Meta:
        model = MessageText
        fields = ('subject', 'body')

