from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import SignUpForm


def register(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Automatically log them in after signup
            return redirect("dashboard")
    else:
        form = SignUpForm()
    return render(request, "register.html", {"form": form})
