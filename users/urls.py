from django.contrib.auth import login, views
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import render, redirect
from django.urls import path

def register(request):
    form = UserCreationForm(request.POST if request.method == "POST" else None)
    if request.method == "POST" and form.is_valid():
        login(request, form.save())
        return redirect("home")
    return render(request, "form.html", {"form": form, "title": "Регистрация", "button": "Зарегистрироваться"})

app_name = "users"
urlpatterns = [
    path("login/", views.LoginView.as_view(), name="login"),
    path("logout/", views.LogoutView.as_view(), name="logout"),
    path("register/", register, name="register"),
]
