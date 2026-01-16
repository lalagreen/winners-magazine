from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.urls import reverse_lazy
from news.forms import CustomUserCreationForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.decorators import login_required
from django.utils.timezone import now, timedelta
from .models import SubscriptionPlan, UserSubscription
from django.conf import settings
import requests
from django.urls import reverse
from django.http import JsonResponse
from .forms import NewsletterSignupForm
from .mailchimp_utils import add_mailchimp_subscriber


class CustomLoginView(LoginView):
    template_name = "login.html"

def register(request):
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect(reverse_lazy('home'))
        else:
            print(form.errors)
    else:
        form = CustomUserCreationForm()
    
    return render(request, "registration/register.html", {"form": form})

@login_required
def subscription_plans(request):
    plans = SubscriptionPlan.objects.all()
    return render(request, "subscriptions/plans.html", {"plans": plans})

@login_required
def subscribe(request, plan_id):
    plan = SubscriptionPlan.objects.get(id=plan_id)
    email = request.user.email
    amount = int(plan.price * 100)  # Convert Naira to Kobo

    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "email": email,
        "amount": amount,
        "currency": "NGN",  # ✅ Set currency to Naira
        "callback_url": request.build_absolute_uri(reverse('accounts:subscription_success')) + f'?plan_id={plan.id}',
    }

    response = requests.post("https://api.paystack.co/transaction/initialize", json=data, headers=headers)
    res_data = response.json()

    if res_data.get('status'):
        auth_url = res_data['data']['authorization_url']
        return redirect(auth_url)
    else:
        print("Paystack Error:", res_data)
        return JsonResponse({"error": res_data.get("message", "Unable to initiate payment")}, status=400)

@login_required
def subscription_success(request):
    reference = request.GET.get('reference')
    plan_id = request.GET.get('plan_id')
    plan = get_object_or_404(SubscriptionPlan, id=plan_id)

    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
    }

    verify_url = f"https://api.paystack.co/transaction/verify/{reference}"
    response = requests.get(verify_url, headers=headers)
    res_data = response.json()

    if res_data.get('data') and res_data['data']['status'] == 'success':
        end_date = now() + timedelta(days=plan.duration)
        UserSubscription.objects.update_or_create(
            user=request.user,
            defaults={'plan': plan, 'end_date': end_date, 'canceled': False}
        )
        # Subscribe and tag user in Mailchimp

        subscribe_user_to_mailchimp(
            email=request.user.email,
            username=request.user.username,
            plan_name=plan.name
        )

        return render(request, "subscriptions/success.html")
    else:
        return HttpResponse("Payment verification failed.", status=400)


@login_required
def cancel_subscription(request):
    user_subscription = UserSubscription.objects.filter(user=request.user).first()
    
    if user_subscription:
        user_subscription.delete()
        remove_mailchimp_subscriber(request.user.email)
        tag_mailchimp_user(request.user.email, "Canceled Plan")
        message = "Your subscription has been successfully canceled."
    else:
        message = "You do not have an active subscription."
    
    return render(request, "subscriptions/cancel.html", {"message": message})

@login_required
def user_dashboard(request):
    """User dashboard to manage profile and subscriptions"""
    subscription = UserSubscription.objects.filter(user=request.user).first()
    return render(request, "registration/user_dashboard.html", {"subscription": subscription})

def newsletter_signup(request):
    if request.method == 'POST':
        form = NewsletterSignupForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            # Subscribe user to Mailchimp
            add_mailchimp_subscriber(email)
            # Optionally show a success message
            return redirect('home')  # Redirect to homepage or thank-you page
    else:
        form = NewsletterSignupForm()
    
    return render(request, 'registration/newsletter_signup.html', {'form': form})