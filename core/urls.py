from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    CashFlowViewSet, StatusViewSet, TypeViewSet,
    CategoryViewSet, SubcategoryViewSet,
    index, cashflow_form, directories
)

router = DefaultRouter()
router.register(r'cashflows', CashFlowViewSet)
router.register(r'statuses', StatusViewSet)
router.register(r'types', TypeViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'subcategories', SubcategoryViewSet)

urlpatterns = [
    # Страницы
    path('', index, name='index'),
    path('cashflow/new/', cashflow_form, name='cashflow_create'),
    path('cashflow/<int:pk>/edit/', cashflow_form, name='cashflow_edit'),
    path('directories/', directories, name='directories'),
    # API
    path('api/', include(router.urls)),
]