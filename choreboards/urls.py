"""
URL configuration for choreboards project.
"""
from django.contrib import admin
from django.urls import path, include
from choreboards_app import views as index_views  # Import the index views

urlpatterns = [
    path('', index_views.home, name='home'),
    path('admin/', admin.site.urls),
]
