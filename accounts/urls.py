"""Defines URL patterns for accounts."""

from django.urls import path, include
from .views import CustomLoginView, register
from news.views import home  # Import your home view


app_name = 'accounts'
urlpatterns = [
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
    path('login/', CustomLoginView.as_view(), name='login'),
    # Registration page.
    path('register/', register, name='register'),
    path('', home, name='home'),
]