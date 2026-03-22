from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, Product

class UserRegisterForm(UserCreationForm):
    user_type = forms.ChoiceField(
        choices=CustomUser.USER_TYPE,
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'password1', 'password2', 'user_type']

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        exclude = ['owner']