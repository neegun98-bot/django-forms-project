from django import forms
from .models import Message

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message
        fields = ['name', 'email', 'text']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ваше имя'}),
            'email': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Ваш email'}),
            'text': forms.Textarea(attrs={'class': 'form-control', 'placeholder': 'Текст сообщения...', 'rows': 5}),
        }

    def clean_text(self):
        text = self.cleaned_data.get('text')
        if not text or not text.strip():
            raise forms.ValidationError('Текст сообщения не может быть пустым.')
        if len(text) > 500:
            raise forms.ValidationError('Текст сообщения не должен превышать 500 символов.')
        return text