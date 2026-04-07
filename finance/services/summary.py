from collections import defaultdict
from django.db.models import Sum
from django.db.models.functions import TruncMonth

from finance.models import FinancialRecord

INCOME = FinancialRecord.RecordType.INCOME
EXPENSE = FinancialRecord.RecordType.EXPENSE


def _base_queryset(queryset=None):
    return queryset or FinancialRecord.objects.all()


def total_income(queryset=None):
    qs = _base_queryset(queryset).filter(type=INCOME)
    return qs.aggregate(total=Sum('amount'))['total'] or 0


def total_expense(queryset=None):
    qs = _base_queryset(queryset).filter(type=EXPENSE)
    return qs.aggregate(total=Sum('amount'))['total'] or 0


def net_balance(queryset=None):
    return total_income(queryset) - total_expense(queryset)


def category_summary(queryset=None):
    qs = _base_queryset(queryset)
    rows = qs.values('category', 'type').annotate(total=Sum('amount')).order_by('category')
    summary = defaultdict(lambda: {'income': 0, 'expense': 0})
    for row in rows:
        summary[row['category']][row['type']] = row['total'] or 0
    return [{'category': k, **v} for k, v in summary.items()]


def monthly_summary(queryset=None):
    qs = _base_queryset(queryset)
    rows = (
        qs.annotate(month=TruncMonth('date'))
        .values('month', 'type')
        .annotate(total=Sum('amount'))
        .order_by('month')
    )
    summary = defaultdict(lambda: {'income': 0, 'expense': 0})
    for row in rows:
        month_key = row['month'].strftime('%Y-%m')
        summary[month_key][row['type']] = row['total'] or 0
    result = []
    for month, values in summary.items():
        income = values['income']
        expense = values['expense']
        result.append({'month': month, 'income': income, 'expense': expense, 'net': income - expense})
    return sorted(result, key=lambda x: x['month'])
