from django.forms import ModelForm
from .models import Fisher
from django import forms

class FisherForm(ModelForm):
    class Meta:
        model = Fisher
        fields = ['name','username','email', 'password', 'fishing_rod']
        widgets = {
            'username': forms.TextInput(attrs={'placeholder': 'Username', 'class': 'form-control'}),
            'name': forms.TextInput(attrs={'placeholder': 'Nome completo', 'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'placeholder': 'ex: SeuEmail@gmail.com', 'class': 'form-control'}),
            'password': forms.PasswordInput(attrs={'placeholder': 'Crie uma senha', 'class': 'form-control'}),
            'fishing_rod': forms.HiddenInput(),
        }
        labels = {
            'username': 'Nome de usuário',
            'name': 'Nome completo',
            'email': 'Email',
            'password': 'Senha',
        }
        
