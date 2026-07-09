from rest_framework import serializers
from .models import Status, Type, Category, Subcategory, CashFlow

class StatusSerializer(serializers.ModelSerializer):
    class Meta:
        model = Status
        fields = '__all__'

class TypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Type
        fields = '__all__'

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = '__all__'

class SubcategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Subcategory
        fields = '__all__'

class CashFlowSerializer(serializers.ModelSerializer):
    status_name = serializers.CharField(source='status.name', read_only=True)
    type_name = serializers.CharField(source='type.name', read_only=True)
    category_name = serializers.CharField(source='category.name', read_only=True)
    subcategory_name = serializers.CharField(source='subcategory.name', read_only=True)

    class Meta:
        model = CashFlow
        fields = '__all__'
        read_only_fields = ['id']

    def validate(self, data):
        # Проверка связи тип-категория
        if data.get('category') and data.get('type') and data['category'].type != data['type']:
            raise serializers.ValidationError("Категория не относится к выбранному типу")
        # Проверка связи категория-подкатегория
        if data.get('subcategory') and data.get('category') and data['subcategory'].category != data['category']:
            raise serializers.ValidationError("Подкатегория не относится к выбранной категории")
        return data