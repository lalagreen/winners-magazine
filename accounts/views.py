from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView

class CustomLoginView(LoginView):
    template_name = "login.html"

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Log the user in after registration
            return redirect(reverse_lazy('news:home'))  # Redirect to home page after successful registration
    else:
        form = UserCreationForm()
    
    return render(request, "registration/register.html", {"form": form})