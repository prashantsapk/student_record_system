from django import forms
from .models import Student,Account


class StudentForm(forms.ModelForm):
    
    class Meta:
        model = Student
        fields = ("name","studentid","classroom","course")

class LoginForm(forms.ModelForm):
    
    class Meta:
        model = Account
        fields = ("email","password")
