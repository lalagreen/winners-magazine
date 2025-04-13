from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.urls import reverse_lazy
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now, timedelta
from .models import SubscriptionPlan, UserSubscription
from django.conf import settings
import stripe

stripe.api_key = settings.STRIPE_SECRET_KEY

class CustomLoginView(LoginView):
    template_name = "login.html"

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in after registration
            return redirect(reverse_lazy('home'))  # Redirect to home page after successful registration
        else:
            print(form.errors)  # Debugging: Print form errors in the terminal
    else:
        form = UserCreationForm()
    
    return render(request, "registration/register.html", {"form": form})

@login_required
def subscription_plans(request):
    plans = SubscriptionPlan.objects.all()
    return render(request, "subscriptions/plans.html", {"plans": plans})

@login_required
def subscribe(request, plan_id):
    plan = SubscriptionPlan.objects.get(id=plan_id)
    checkout_session = stripe.checkout.Session.create(
        payment_method_types=['card'],
        line_items=[{
            'price_data': {
                'currency': 'usd',
                'product_data': {'name': plan.name},
                'unit_amount': int(plan.price * 100),
            },
            'quantity': 1,
        }],
        mode='payment',
        success_url=request.build_absolute_uri('/subscriptions/success/'),
        cancel_url=request.build_absolute_uri('/subscriptions/cancel/'),
    )
    return redirect(checkout_session.url, code=303)

@login_required
def subscription_success(request):
    plan_id = request.GET.get('plan_id')
    plan = get_object_or_404(SubscriptionPlan, id=plan_id)
    end_date = now() + timedelta(days=plan.duration)

    # Create or update subscription
    UserSubscription.objects.update_or_create(
        user=request.user, defaults={'plan': plan, 'end_date': end_date, 'canceled': False}
    )
    return render(request, "subscriptions/success.html")

@login_required
def cancel_subscription(request):
    user_subscription = UserSubscription.objects.filter(user=request.user).first()
    
    if user_subscription:
        user_subscription.delete()  # Cancel subscription by deleting the record
        message = "Your subscription has been successfully canceled."
    else:
        message = "You do not have an active subscription."
    
    return render(request, "subscriptions/cancel.html", {"message": message})

@login_required
def user_dashboard(request):
    """User dashboard to manage profile and subscriptions"""
    subscription = UserSubscription.objects.filter(user=request.user).first()
    return render(request, "registration/user_dashboard.html", {"subscription": subscription})