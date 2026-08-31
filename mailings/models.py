from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
from datetime import timedelta


class Client(models.Model):
    email = models.EmailField(unique=True, verbose_name='емейл для доставки')
    name = models.CharField(verbose_name='имя', max_length=20, blank=True)
    lastname = models.CharField(verbose_name='фамилия', max_length=20, blank=True)
    comment = models.CharField(verbose_name='комментарий', max_length=50, blank=True)
    creator = models.ForeignKey(get_user_model(), verbose_name='добавивший', related_name='clients', on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return self.email


class MessageText(models.Model):
    subject = models.CharField(verbose_name='тема', max_length=30)
    body = models.TextField(verbose_name='тело письма')
    creator = models.ForeignKey(get_user_model(), verbose_name='добавивший', related_name='messages', on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return self.subject


class MailingSettings(models.Model):

    statuses = {
        'D': 'done',
        'C': 'created',
        'G': 'going'
    }

    periods = {
        '0': 'всего один раз',
        'm': 'один раз в минуту',
        'D': 'ежедневно',
        'W': 'еженедельно',
        'M': 'ежемесячно'
    }

    name = models.CharField(max_length=50, verbose_name='название', unique=True)
    begin = models.DateTimeField(verbose_name='дата и время первой рассылки', default=(timezone.now()+timedelta(minutes=3)))
    end = models.DateTimeField(verbose_name='окончание рассылки', default=(timezone.now()+timedelta(days=1)))
    period = models.CharField(verbose_name='периодичность', default='0', choices=periods)
    status = models.CharField(verbose_name='текущий статус', default='C', choices=statuses)
    last_sent = models.DateTimeField(verbose_name='последняя отправка', blank=True, null=True)
    next_sent = models.DateTimeField(verbose_name='следующая отправка', blank=True, default=(timezone.now()+timedelta(days=1)))
    message = models.ForeignKey(MessageText, verbose_name='сообщение', related_name='mailings', on_delete=models.SET_NULL, blank=True, null=True)
    clients = models.ManyToManyField(Client, verbose_name='получатели рассылки', related_name='mailings')
    creator = models.ForeignKey(get_user_model(), verbose_name='добавивший', related_name='mailings', on_delete=models.CASCADE, blank=True, null=True)

    def __str(self):
        return self.name


class MailingTry(models.Model):
    sent = models.DateTimeField(verbose_name='последняя попытка отправки')
    status = models.BooleanField(verbose_name='статус попытки')
    server_reply = models.CharField(verbose_name='ответ почтового сервера', max_length=50)
    settings = models.ForeignKey(MailingSettings, verbose_name='настройки', related_name='mailing_tries', on_delete=models.CASCADE, blank=True, null=True)

    def __str__(self):
        return self.last_sent

