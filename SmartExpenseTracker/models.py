from django.db import models

class Transaction(models.Model):
    TRANSACTION_TYPES = [
        ('income', 'Income'),
        ('expense', 'Expense'),
        ('savings', 'Savings'),
        ('investment', 'Investment'),
        ('other', 'Other'),
    ]
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    title = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    transaction_type = models.CharField(max_length=10, choices=TRANSACTION_TYPES)
    date = models.DateField()
    category = models.CharField(max_length=200, blank=True, null=True)
    description = models.TextField(blank=True, null=True)  # ✅ added

    def __str__(self):
        return f"{self.title} - {self.amount} ({self.transaction_type})"


class Goal(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    target_amount = models.DecimalField(max_digits=10, decimal_places=2)
    current_amount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    deadline = models.DateField()

    def __str__(self):
        return self.name

    def progress_percentage(self):
        if self.target_amount > 0:
            return round((self.current_amount / self.target_amount) * 100, 2)
        return 0

    def is_achieved(self):
        return self.current_amount >= self.target_amount

    def days_left(self):
        from datetime import date
        delta = self.deadline - date.today()
        return delta.days if delta.days >= 0 else 0
