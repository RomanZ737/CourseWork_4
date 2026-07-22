from django import forms
from .models import Recipient


class RecipientsForm(forms.ModelForm):
    class Meta:
        model = Recipient
        fields = ['email', 'full_name', 'comment']
        labels = {
            'email': 'Email',
            'full_name': 'ФИО',
            'comment': 'Краткий коммент'
        }