from django.shortcuts import render
from django.http import HttpResponse

# App views

#index view
def home(request):
    return render(request, "home.html")