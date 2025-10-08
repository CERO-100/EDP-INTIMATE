from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib import messages
from .forms import CustomUserCreationForm
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth.models import User
from .models import Employee, Issue

def is_admin(user):
    return user.is_superuser

@user_passes_test(is_admin)
def admin_dashboard(request):
    total_users = User.objects.count()
    total_employees = Employee.objects.count()
    total_issues = Issue.objects.count()
    pending_issues = Issue.objects.filter(status='Pending').count()
    resolved_issues = Issue.objects.filter(status='Resolved').count()

    context = {
        'total_users': total_users,
        'total_employees': total_employees,
        'total_issues': total_issues,
        'pending_issues': pending_issues,
        'resolved_issues': resolved_issues,
    }

    return render(request, 'myapp/admin_dashboard.html', context)


def home(request):
    return render(request, 'myapp/home.html')

def register(request):
    if request.method == 'POST':
        print("Form submitted")
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            print("Registered:", user.username)
            messages.success(request, "Registration successful.")
            return redirect('login')
        else:
            print("Form errors:", form.errors)
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserCreationForm()
    return render(request, 'myapp/register.html', {'form': form})


    

def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('home') 
        else:
            messages.error(request, 'Invalid username or password')
    return render(request, 'myapp/login.html')

def about(request):
    return render(request, 'myapp/about.html')

def dashboard(request):
    return render(request, 'myapp/dashboard.html')
