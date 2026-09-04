from django import forms
from myapp1.models import User,Product,Category,Order

#user form
class User_Form(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=User
        fields=['name','email','password']
        

#registartion form
class Registration_Form(forms.ModelForm):
    confirm_password=forms.CharField(widget=forms.PasswordInput())
    class Meta:
        model=User
        fields=['name','email','password','confirm_password']
    def clean(self):
        cleaned_data=super().clean()
        password=cleaned_data.get('password')
        confirm_password=cleaned_data.get('confirm_password')
        if password!=confirm_password:
            raise forms.ValidationError("password and confirm password does not match")
        return cleaned_data

#login form
class Login_Form(forms.ModelForm):
    password=forms.CharField(widget=forms.PasswordInput())

    class Meta:
        model=User
        fields=['email','password']
        

#product form
class Product_Form(forms.ModelForm):
    class Meta:
        model=Product
        fields=['name','price','description','category']

#category form
class Category_Form(forms.ModelForm):
    class Meta:
        model=Category
        fields=['name']

#checkout form
class Checkout_Form(forms.ModelForm):
    class Meta:
        model=Order
        fields=['address','phone_number','payment_method']