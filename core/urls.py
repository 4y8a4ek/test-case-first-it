from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import CashFlowViewSet, StatusViewSet, TypeViewSet, CategoryViewSet, SubcategoryViewSet, index

router = DefaultRouter()
router.register(r'cashflows', CashFlowViewSet)
router.register(r'statuses', StatusViewSet)
router.register(r'types', TypeViewSet)
router.register(r'categories', CategoryViewSet)
router.register(r'subcategories', SubcategoryViewSet)

urlpatterns = [
    path('', index, name='index'),  # главная страница
    path('api/', include(router.urls)),  # API
]