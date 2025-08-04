from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate,login
def home(request):
    return render(request, "index.html")

def user_login(request):
    if request.method =="POST":
        username = request.POST['username']
        password = request.POST['password']

        if not User.objects.filter(username=username).first():
            messages.error(request, f"This {username} already exists!")
            return redirect("login")

        user = authenticate(request, username =username, password=password)

        if not user:
            messages.error(request, f"Invalid login credential!")
            return redirect("login")
        login(request, user)
        return redirect ("homepage")


    return render(request, "login.html")

def user_register(request):
    if request.method == "POST":
        fname = request.POST['first_name']
        lname = request.POST['last_name']
        email = request.POST['email']
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        user_obj = User.objects.filter(username=username).first()
        if user_obj:
            messages.error(request, f"This {username} already exists!")
            return redirect("register")

        user_obj = User.objects.filter(email=email).first()
        if user_obj:
            messages.error(request, f"This {email} already exists!")
            return redirect("register")

        if password1 != password2:
            messages.error(request, "Password and confirm password are not the same!")
            return redirect("register")

        user_obj = User(
            first_name=fname,
            last_name=lname,
            email=email,
            username=username,
        )
        user_obj.set_password(password1)
        user_obj.save()
        messages.success(request, f"New user created with {email} and {username}!")
        return redirect("login")

    return render(request, "register.html")
