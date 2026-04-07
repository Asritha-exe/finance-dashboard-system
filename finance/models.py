from django.db import models
from django.conf import settings


class FinancialRecord(models.Model):
    class RecordType(models.TextChoices):
        INCOME = 'income', 'Income'
        EXPENSE = 'expense', 'Expense'

    amount = models.FloatField()
    type = models.CharField(max_length=7, choices=RecordType.choices)
    category = models.CharField(max_length=100)
    date = models.DateField()
    notes = models.TextField(blank=True)
    created_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='records')

    class Meta:
        ordering = ['-date', '-id']

    def __str__(self):
        return f"{self.type} {self.amount} on {self.date}"
