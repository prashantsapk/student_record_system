from django.shortcuts import render,redirect

# Create your views here.

def redirecttohomepage(request):
    return redirect('homepage')