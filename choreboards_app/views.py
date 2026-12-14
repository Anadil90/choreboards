from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect


# App views

# Home view
def home(request):
    return render(request, "home.html")

# Signup page view
def signup(request):
    return render(request, "signup.html")

def signup(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            # Check if username already exists
            if User.objects.filter(username=username).exists():
                return render(request, "signup_failure.html", {
                    "message": "That username is already in use."
                })

            # Check if email already exists
            if User.objects.filter(email=email).exists():
                return render(request, "signup_failure.html", {
                    "message": "That email address is already registered."
                })

            # Create user
            User.objects.create_user(
                username=username,
                email=email,
                password=password
            )

            return render(request, "signup_success.html")

        except Exception as e:
            return render(request, "signup_failure.html", {
                "message": f"Account creation failed: {e}"
            })

    return render(request, "signup.html")

from django.contrib.auth import authenticate, login
from django.shortcuts import render, redirect


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("home")

        return render(
            request,
            "login.html",
            {"error": "Invalid username or password."}
        )

    return render(request, "login.html")

def logout_view(request):
    logout(request)
    return redirect("home")