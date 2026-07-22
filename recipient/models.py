from django.db import models
from users.models import CustomUser


class Recipient(models.Model):
    email = models.EmailField(unique=True, verbose_name='email address')
    full_name = models.CharField(max_length=100, verbose_name='full name', help_text='ФИО')
    comment = models.TextField(verbose_name='comment', help_text='Краткий комментарий')
    owner = models.ForeignKey(CustomUser, on_delete=models.CASCADE, default=1)

    def __str__(self):
        return f'ФИО: {self.full_name}, email: {self.email}'

    class Meta:
        verbose_name = 'Получатель'
        verbose_name_plural = 'Получатели'
        ordering = ['full_name']
        permissions = [
            ("can_delete", "Can promote student"),
            ("can_update", "Can expel student"),
        ]
