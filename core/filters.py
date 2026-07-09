from django_filters import rest_framework as filters
from .models import CashFlow, Status, Type, Category, Subcategory

class CashFlowFilter(filters.FilterSet):
    date_from = filters.DateFilter(field_name='date', lookup_expr='gte')
    date_to = filters.DateFilter(field_name='date', lookup_expr='lte')
    status = filters.ModelChoiceFilter(queryset=Status.objects.all())
    type = filters.ModelChoiceFilter(queryset=Type.objects.all())
    category = filters.ModelChoiceFilter(queryset=Category.objects.all())
    subcategory = filters.ModelChoiceFilter(queryset=Subcategory.objects.all())

    class Meta:
        model = CashFlow
        fields = ['date_from', 'date_to', 'status', 'type', 'category', 'subcategory']