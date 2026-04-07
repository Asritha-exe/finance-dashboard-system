from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response

from core.permissions import RecordPermission, IsAnalystOrAdmin
from .models import FinancialRecord
from .serializers import FinancialRecordSerializer
from .services import summary, records


class FinancialRecordViewSet(viewsets.ModelViewSet):
    queryset = FinancialRecord.objects.select_related('created_by').all()
    serializer_class = FinancialRecordSerializer
    permission_classes = [RecordPermission]
    filterset_fields = ['date', 'category', 'type']

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)


class DashboardViewSet(viewsets.ViewSet):
    permission_classes = [IsAnalystOrAdmin]

    def get_queryset(self):
        return FinancialRecord.objects.all()

    @action(detail=False, methods=['get'])
    def total_income(self, request):
        return Response({'total_income': summary.total_income(self.get_queryset())})

    @action(detail=False, methods=['get'])
    def total_expense(self, request):
        return Response({'total_expense': summary.total_expense(self.get_queryset())})

    @action(detail=False, methods=['get'])
    def net_balance(self, request):
        return Response({'net_balance': summary.net_balance(self.get_queryset())})

    @action(detail=False, methods=['get'])
    def category_summary(self, request):
        return Response({'category_summary': summary.category_summary(self.get_queryset())})

    @action(detail=False, methods=['get'])
    def recent_transactions(self, request):
        recent = records.recent_transactions(self.get_queryset())
        data = FinancialRecordSerializer(recent, many=True).data
        return Response({'recent_transactions': data})

    @action(detail=False, methods=['get'])
    def monthly_summary(self, request):
        return Response({'monthly_summary': summary.monthly_summary(self.get_queryset())})

    @action(detail=False, methods=['get'])
    def summary(self, request):
        qs = self.get_queryset()
        payload = {
            'total_income': summary.total_income(qs),
            'total_expense': summary.total_expense(qs),
            'net_balance': summary.net_balance(qs),
            'category_summary': summary.category_summary(qs),
            'monthly_summary': summary.monthly_summary(qs),
        }
        return Response(payload)
