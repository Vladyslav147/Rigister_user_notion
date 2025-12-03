from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from .models import Note

class NoteForm(forms.ModelForm):
    class Meta:
        model = Note
        fields = ['title', 'text']
        widgets = {'title': forms.TextInput(attrs={'class': 'reg-input', 'placeholder': 'Заголовок заметки'}), 
                   'text': forms.Textarea(attrs={'class': 'reg-input', 'placeholder': 'Текст заметки...', 'rows': 3})}



class UserRegisterForm(UserCreationForm):
    # 1. Поле Email (добавляем, так как его не было)
    email = forms.EmailField(
        required=True,
        widget=forms.EmailInput(attrs={
            'class': 'reg-input', 
            'placeholder': 'Введите email'
        })
    )

    # 2. Поле Username (переписываем, чтобы добавить стиль)
    username = forms.CharField(
        required=True,
        widget=forms.TextInput(attrs={
            'class': 'reg-input', 
            'placeholder': 'Придумайте логин'
        })
    )

    # 3. Поле Пароль 1 (основной)
    password1 = forms.CharField(
        label='Пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'reg-input', 
            'placeholder': 'Придумайте пароль'
        })
    )

    # 4. Поле Пароль 2 (подтверждение)
    password2 = forms.CharField(
        label='Повторите пароль',
        widget=forms.PasswordInput(attrs={
            'class': 'reg-input', 
            'placeholder': 'Повторите пароль'
        })
    )

    class Meta:
        model = User
        # Перечисляем все поля, которые мы описали выше
        fields = ['username', 'email', 'password1', 'password2']
        
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('Этот адрес электронной почты уже используется.')
        return email
    