from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

from .models import Comment


class RegisterForm(UserCreationForm):
    """Форма регистрации с обязательным email."""
    email = forms.EmailField(label='Email', required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # добавляем единый CSS-класс всем полям формы
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-input'


class CommentForm(forms.ModelForm):
    """Форма добавления комментария."""
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'class': 'form-input',
                'rows': 3,
                'placeholder': 'Напишите комментарий…',
            }),
        }
        labels = {'text': ''}
