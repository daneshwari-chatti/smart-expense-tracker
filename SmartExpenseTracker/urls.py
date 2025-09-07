from django.urls import path
from django.contrib.auth.views import LoginView, LogoutView
from .views import RegisterView, DashboardView, TransactionCreateView, TransactionListView, GoalCreateView
from django.shortcuts import redirect

urlpatterns = [
    path('', lambda request: redirect('dashboard'), name='home'),
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', LoginView.as_view(template_name='registration/login.html'), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('dashboard/', DashboardView.as_view(), name='dashboard'),
    path('transaction/add/', TransactionCreateView.as_view(), name='transaction_add'),
    path('transactions/', TransactionListView.as_view(), name='transaction_list'),
    path('goal/add/', GoalCreateView.as_view(), name='goal_add'),
]