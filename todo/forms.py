from django import forms
from django.contrib.auth import get_user_model
from .models import Task, Prompt
from django.contrib.auth.models import User

from django.core.exceptions import ValidationError




# class TaskAddForm(forms.ModelForm):
class loginForm(forms.Form):
    username = forms.CharField(label ='Username')
    password = forms.CharField(label='password', widget=forms.PasswordInput)


    # def clean_username(self):
    #     data = self.cleaned_data['username']
    #     if "invalid" in data:
    #         raise ValidationError("Username contains invalid characters.")
        
    
    
class promptForm(forms.ModelForm):
    class Meta:
        model = Prompt
        fields = ['prompt']
        widgets = {
            'prompt': forms.TextInput(attrs={'id': 'prompt'}),
        }

