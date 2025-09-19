from django.shortcuts import render, redirect
from django.contrib.auth.models import auth
from django.contrib.auth import authenticate
from django.contrib.auth.decorators import login_required
from .forms import CreateUserForm, LoginForm


def home(request):
    return render(request, "pages/home.html")

def about(request):
    return render(request, "pages/about.html")

def contactus(request):
    return render(request, "pages/contact_us.html")

def register(request):
    form = CreateUserForm()

    if request.method ==  "POST":
        form = CreateUserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('')

    context = {"form": form,
               "whatevers": "something_in_it"
               }
    
    return render(request, "pages/register.html", context = context)

def login(request):

    form = LoginForm()

    if request.method == "POST":
        form = LoginForm(request, data = request.POST) # as this is a custom form
        if form.is_valid():
            username = request.POST.get("username")
            password = request.POST.get("password")

            user = authenticate(request, username=username, password=password)

            if user is not None:
                auth.login(request, user)
                return redirect('')
    context = {
        "form": form,
    }

    return render(request, "pages/login.html", context = context)

def log_off(request):
    auth.logout(request)
    return redirect('')
    

@login_required(login_url='login')
def protected(request):
    return render(request, "pages/protected.html")