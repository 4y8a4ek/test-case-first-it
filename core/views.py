from rest_framework import viewsets
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework import status
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import render
from django.core.cache import cache
from .models import Status, Type, Category, Subcategory, CashFlow
from .serializers import (
    StatusSerializer, TypeSerializer, CategorySerializer,
    SubcategorySerializer, CashFlowSerializer
)
from .filters import CashFlowFilter


class CashFlowViewSet(viewsets.ModelViewSet):
    queryset = CashFlow.objects.all()
    serializer_class = CashFlowSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_class = CashFlowFilter

    def list(self, request, *args, **kwargs):
        cache_key = f"cashflow_list_{request.GET.urlencode()}"
        cached_data = cache.get(cache_key)
        if cached_data is not None:
            return Response(cached_data)
        response = super().list(request, *args, **kwargs)
        cache.set(cache_key, response.data, 60 * 5)  # 5 минут
        return response

    def create(self, request, *args, **kwargs):
        response = super().create(request, *args, **kwargs)
        cache.clear()
        return response

    def update(self, request, *args, **kwargs):
        response = super().update(request, *args, **kwargs)
        cache.clear()
        return response

    def destroy(self, request, *args, **kwargs):
        response = super().destroy(request, *args, **kwargs)
        cache.clear()
        return response

    # ----- НОВЫЙ ЭНДПОИНТ ДЛЯ ИМПОРТА -----
    @action(detail=False, methods=['post'], url_path='import')
    def import_transactions(self, request):
        """
        Массовый импорт транзакций.
        Ожидается список объектов с полями:
        {
            "date": "2025-01-01",
            "status": 1,      # ID статуса
            "type": 1,        # ID типа
            "category": 1,    # ID категории
            "subcategory": 1, # ID подкатегории
            "amount": 1000.00,
            "comment": "необязательно"
        }
        """
        data = request.data
        if not isinstance(data, list):
            return Response(
                {"error": "Ожидается список объектов"},
                status=status.HTTP_400_BAD_REQUEST
            )

        created = []
        errors = []

        for idx, item in enumerate(data):
            serializer = self.get_serializer(data=item)
            if serializer.is_valid():
                try:
                    serializer.save()
                    created.append(serializer.data)
                except Exception as e:
                    errors.append({"index": idx, "error": str(e)})
            else:
                errors.append({"index": idx, "errors": serializer.errors})

        if created:
            cache.clear()

        return Response({
            "created": len(created),
            "errors": errors,
            "created_items": created if len(created) <= 10 else f"{len(created)} items"
        }, status=status.HTTP_201_CREATED if created else status.HTTP_400_BAD_REQUEST)

    # ----- ДОПОЛНИТЕЛЬНО: ПОЛУЧИТЬ ПРИМЕР СТРУКТУРЫ ДЛЯ ИМПОРТА -----
    @action(detail=False, methods=['get'], url_path='import-example')
    def import_example(self, request):
        example = [
            {
                "date": "2025-01-01",
                "status": 1,
                "type": 1,
                "category": 1,
                "subcategory": 1,
                "amount": 1000.00,
                "comment": "Пример транзакции"
            }
        ]
        return Response(example)


class StatusViewSet(viewsets.ModelViewSet):
    queryset = Status.objects.all()
    serializer_class = StatusSerializer


class TypeViewSet(viewsets.ModelViewSet):
    queryset = Type.objects.all()
    serializer_class = TypeSerializer


class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class SubcategoryViewSet(viewsets.ModelViewSet):
    queryset = Subcategory.objects.all()
    serializer_class = SubcategorySerializer


# ----- СТРАНИЦЫ -----
def index(request):
    return render(request, 'core/index.html')


def cashflow_form(request, pk=None):
    return render(request, 'core/cashflow_form.html', {'pk': pk})


def directories(request):
    return render(request, 'core/directories.html')