from django import forms
from .models import Message




class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['subject', 'content']
        labels = {
            'subject': 'Тема письма',
            'content': 'Текст письма',
        }
        widgets = {
            'content': forms.Textarea(attrs={'rows': 5}),
        }