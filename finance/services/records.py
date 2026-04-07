from finance.models import FinancialRecord


def recent_transactions(queryset=None, limit=5):
    qs = queryset or FinancialRecord.objects.all()
    return qs.order_by('-date', '-id')[:limit]
