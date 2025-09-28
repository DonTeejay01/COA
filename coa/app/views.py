from django.shortcuts import render, redirect
from django.http import HttpResponse 

def home(request):
    return render(request, "home.html")

def contactus(request):
    return render(request, "contactus.html")

def login(request):
    return render(request, "login.html")

def signup(request):
    return render(request, "signup.html")

# Create your views here.
