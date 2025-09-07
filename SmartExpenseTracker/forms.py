from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from SmartExpenseTracker.models import Transaction, Goal

class RegisterForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']


class TransactionForm(forms.ModelForm):
    class Meta:
        model = Transaction
        fields = ['title', 'amount', 'transaction_type', 'date', 'category', 'description']  # ✅ added description
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date'}),
        }


class GoalForm(forms.ModelForm):
    class Meta:
        model = Goal
        fields = ['name', 'target_amount', 'current_amount', 'deadline']
        widgets = {
            'deadline': forms.DateInput(attrs={'type': 'date'}),
        }
