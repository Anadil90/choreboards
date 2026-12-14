"""
URL configuration for choreboards project.
"""
from django.urls import path
from django.contrib import admin
from django.urls import path, include
from choreboards_app import views as app_views  # Import the index views

urlpatterns = [
    path('', app_views.home, name='home'),
    path('signup/', app_views.signup, name='signup'),
    path("login/", app_views.login_view, name="login"),
    path("logout/", app_views.logout_view, name="logout")
]
