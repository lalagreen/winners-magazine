"""Defines URL patterns for accounts."""

from django.urls import path, include
from .views import CustomLoginView, register, subscription_plans, subscribe, subscription_success, cancel_subscription, user_dashboard, newsletter_signup
 
from news.views import home  # Import your home view


app_name = 'accounts'
urlpatterns = [
    # Include default auth urls.
    path('', include('django.contrib.auth.urls')),
    path('login/', CustomLoginView.as_view(), name='login'),
    # Registration page.
    path('register/', register, name='register'),
    path('', home, name='home'),
    path('plans/', subscription_plans, name='subscription_plans'),
    path('subscribe/<int:plan_id>/', subscribe, name='subscribe'),
    path('success/', subscription_success, name='subscription_success'),
    path('cancel/', cancel_subscription, name='cancel_subscription'),
    path("dashboard/", user_dashboard, name="user_dashboard"),
    path('newsletter-signup/', newsletter_signup, name='newsletter_signup'),
]