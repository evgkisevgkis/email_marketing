from django.db import models
from django.contrib.auth.models import AbstractUser

from secrets import choice
from string import ascii_letters, digits


class User(AbstractUser):
    username = None
    email = models.EmailField(unique=True)
    name = models.CharField(max_length=20, verbose_name='имя', blank=True)
    lastname = models.CharField(max_length=20, verbose_name='фамилия', blank=True)
    phone = models.CharField(max_length=15, verbose_name='телефон', blank=True)
    code = models.CharField(max_length=10, verbose_name='код для верификации',
                            blank=True, null=True, default=None)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []

    def save(self, *args, **kwargs):
        if not self.code:
            self.is_active = False
            symbols = ascii_letters + digits
            new_code = ''.join(choice(symbols) for _ in range(10))
            self.code = new_code
        super().save(*args, **kwargs)
