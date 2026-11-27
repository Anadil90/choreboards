from django.shortcuts import render
from django.http import HttpResponse

# App views

#index view
def index(request):
    return HttpResponse("Welcome to choreboards")