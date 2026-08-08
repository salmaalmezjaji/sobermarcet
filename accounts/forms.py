from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
        'placeholder': 'البريد الإلكتروني',
        'class': 'form-control',
    }))
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'placeholder': 'الاسم الأول',
        'class': 'form-control',
    }))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={
        'placeholder': 'اسم العائلة',
        'class': 'form-control',
    }))

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2')

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.setdefault('class', 'form-control')


class LoginForm(AuthenticationForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            field.widget.attrs.setdefault('class', 'form-control')
            if name == 'username':
                field.widget.attrs.setdefault('placeholder', 'اسم المستخدم')
            elif name == 'password':
                field.widget.attrs.setdefault('placeholder', 'كلمة المرور')
