from django.shortcuts import render
from django.http import HttpResponse

# App views

# Home view
def home(request):
    return render(request, "home.html")

# Signup page view
def signup(request):
    return render(request, "signup.html")