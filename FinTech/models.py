from django.db import models
from datetime import date
from django.utils import timezone
from django.contrib.auth.models import User

# For Income Categories
class IncomeCategory(models.Model):
    name = models.CharField(max_length=50)
    user = models.ForeignKey(User, related_name='income_categories', on_delete=models.CASCADE)

    def __str__(self):
        return self.name

# For Expense Categories
class ExpenseCategory(models.Model):
    name = models.CharField(max_length=50)
    user = models.ForeignKey(User, related_name='expense_categories', on_delete=models.CASCADE)

    def __str__(self):
        return self.name

class Income(models.Model):
    user = models.ForeignKey(User, related_name='incomes', on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    # Use a callable (no parentheses) so the default is evaluated at object creation
    date = models.DateField(default=date.today)
    amount = models.FloatField()
    category = models.ForeignKey(IncomeCategory, related_name='incomes', on_delete=models.CASCADE)
    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Income of Rs.{self.amount} for {self.name}"

class Expense(models.Model):
    user = models.ForeignKey(User, related_name='expenses', on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    # If you want date only:
    date = models.DateField(default=date.today)
    # If you prefer date+time, use: date = models.DateTimeField(default=timezone.now)
    amount = models.FloatField()
    category = models.ForeignKey(ExpenseCategory, related_name='expenses', on_delete=models.CASCADE)
    note = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"Rs.{self.amount} spent for {self.name}"

class Budget(models.Model):
    user = models.ForeignKey(User, related_name='budgets', on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    balance = models.FloatField(default=0)
    details = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name

class Account(models.Model):
    user = models.ForeignKey(User, related_name='accounts', on_delete=models.CASCADE)
    name = models.CharField(max_length=50)
    balance = models.FloatField(default=0)
    details = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.name
