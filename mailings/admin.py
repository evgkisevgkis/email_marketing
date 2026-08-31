from django.contrib import admin

from .models import *


admin.site.register(MailingSettings)

admin.site.register(MessageText)

admin.site.register(Client)

admin.site.register(MailingTry)

