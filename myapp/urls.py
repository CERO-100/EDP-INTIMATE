from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard', views.dashboard, name='dashboard'),
    path('register', views.register, name='register'),
    path('login', views.login_view, name='login'),
    path('home', views.home, name='home'),
    path('about', views.about, name='about'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
]
