from django.contrib import admin

from .models import FinancialRecord


@admin.register(FinancialRecord)
class FinancialRecordAdmin(admin.ModelAdmin):
    list_display = ('id', 'type', 'amount', 'category', 'date', 'created_by')
    list_filter = ('type', 'category', 'date')
