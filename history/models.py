from django.db import models
from mailing.models import Mailing
from recipient.models import Recipient


SENT_STATUS = [
    ('success', 'Успешно'),
    ('failed', 'Не успешно'),
]

class History(models.Model):
    attempt_time = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=10, choices=SENT_STATUS, default='success')
    server_response = models.TextField(max_length=500, help_text='Ответ сервера')
    mailing = models.ForeignKey(Mailing, on_delete=models.CASCADE)
    recipient = models.ForeignKey(Recipient, on_delete=models.CASCADE)

    def __str__(self):
        return f'{self.mailing} -> {self.recipient} ({self.status})'

    class Meta:
        verbose_name = 'Попытка отправки'
        verbose_name_plural = 'Попытки отправки'
        ordering = ['-attempt_time']