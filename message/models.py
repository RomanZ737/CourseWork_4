from django.db import models



class Message(models.Model):
    subject = models.CharField(max_length=100, verbose_name='email_subject', help_text='Тема письма')
    content =  models.TextField(verbose_name='email_body', help_text='Текст письма')

    def __str__(self):
        return self.subject

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['subject']
