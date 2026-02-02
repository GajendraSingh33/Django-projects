from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import logout, login as auth_login
from django.contrib.auth import authenticate


# Create your views here.
def index(request):
    if request.user.is_anonymous:
        return redirect('login')
    return render(request, 'index.html')

def login(request):
    if request.user.is_authenticated:
        return redirect('home')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        # check if user has entered correct credentials
        user = authenticate(username=username, password=password)

        if user is not None:
            # A backend authenticated the credentials
            auth_login(request, user)
            return redirect('home')
        else:
            # No backend authenticated the credentials
            return render(request, 'login.html', {'error': 'Invalid credentials'})
        
    return render(request, 'login.html')


def logoutuser(request):
    logout(request)
    return redirect('login')