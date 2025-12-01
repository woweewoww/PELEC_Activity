from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import AuthenticationForm
from .forms import RegisterForm
from .models import Student

def register_user(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            Student.objects.create(
                user=user,
                first_name=user.first_name,
                last_name=user.last_name,
                email=user.email,
            )
            
            return redirect('login_user')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})
def login_user(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})

def logout_user(request):
    logout(request)
    return redirect('login_user') 

def dashboard(request):
    return render(request, 'accounts/dashboard.html')

# @login_required
# def student_profile(request):
#         student = Student.objects.get(user=request.user)
#         return render(request, 'accounts/student_profile.html', {'student': student})