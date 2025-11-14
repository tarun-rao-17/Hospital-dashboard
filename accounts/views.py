from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .forms import SignupForm, ProfileForm
from .models import Profile


def signup(request):
    # If user is already logged in, redirect them to their dashboard
    if request.user.is_authenticated:
        try:
            profile = Profile.objects.get(user=request.user)
            if profile.user_type == "patient":
                return redirect("patient_dashboard")
            else:
                return redirect("doctor_dashboard")
        except Profile.DoesNotExist:
            return redirect("login")
    if request.method == "POST":
        form = SignupForm(request.POST)
        p_form = ProfileForm(request.POST, request.FILES)

        if form.is_valid() and p_form.is_valid():

            # Check password match
            if form.cleaned_data['password'] != form.cleaned_data['confirm_password']:
                return render(request, "signup.html", {
                    "form": form,
                    "p_form": p_form,
                    "error": "Passwords do not match!"
                })

            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()

            profile = p_form.save(commit=False)
            profile.user = user
            profile.user_type = form.cleaned_data['user_type']
            profile.save()

            return redirect("login")

    else:
        form = SignupForm()
        p_form = ProfileForm()

    return render(request, "signup.html", {"form": form, "p_form": p_form})


def login_user(request):
    # Redirect authenticated users away from login page
    if request.user.is_authenticated:
        try:
            profile = Profile.objects.get(user=request.user)
            if profile.user_type == "patient":
                return redirect("patient_dashboard")
            else:
                return redirect("doctor_dashboard")
        except Profile.DoesNotExist:
            return redirect("login")
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]

        user = authenticate(username=username, password=password)

        if user:
            login(request, user)
            profile = Profile.objects.get(user=user)

            if profile.user_type == "patient":
                return redirect("patient_dashboard")
            else:
                return redirect("doctor_dashboard")

        return render(request, "login.html", {"error": "Invalid username or password"})

    return render(request, "login.html")


@login_required
def patient_dashboard(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, "patient_dashboard.html", {"profile": profile})


@login_required
def doctor_dashboard(request):
    profile = Profile.objects.get(user=request.user)
    return render(request, "doctor_dashboard.html", {"profile": profile})


def logout_user(request):
    # Accept POST or GET for convenience; prefer POST from templates
    if request.method == "POST" or request.method == "GET":
        logout(request)
        return redirect("login")
