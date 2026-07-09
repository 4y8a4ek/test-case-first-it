import random
from datetime import datetime, timedelta
from decimal import Decimal
from django.core.management.base import BaseCommand
from core.models import Status, Type, Category, Subcategory, CashFlow


class Command(BaseCommand):
    def handle(self, *args, **options):
        statuses = self.create_statuses()
        types = self.create_types()
        categories = self.create_categories(types)
        subcategories = self.create_subcategories(categories)
        self.create_transactions(statuses, types, categories, subcategories)

    def create_statuses(self):
        status_names = ['Бизнес', 'Личное', 'Налог']
        statuses = []
        for name in status_names:
            status, _ = Status.objects.get_or_create(name=name)
            statuses.append(status)
        return statuses

    def create_types(self):
        type_names = ['Пополнение', 'Списание']
        types = []
        for name in type_names:
            type_obj, _ = Type.objects.get_or_create(name=name)
            types.append(type_obj)
        return types

    def create_categories(self, types):
        type_map = {t.name: t for t in types}
        categories_data = [
            ('Инфраструктура', 'Списание'),
            ('Маркетинг', 'Списание'),
            ('Офисные расходы', 'Списание'),
            ('Зарплата', 'Списание'),
            ('Аренда', 'Списание'),
            ('Продажи', 'Пополнение'),
            ('Инвестиции', 'Пополнение'),
            ('Кредиты', 'Пополнение'),
            ('Прочие доходы', 'Пополнение'),
        ]
        categories = []
        for name, type_name in categories_data:
            type_obj = type_map.get(type_name)
            if not type_obj:
                continue
            category, _ = Category.objects.get_or_create(name=name, type=type_obj)
            categories.append(category)
        return categories

    def create_subcategories(self, categories):
        category_map = {c.name: c for c in categories}
        subcategories_data = [
            ('VPS', 'Инфраструктура'),
            ('Proxy', 'Инфраструктура'),
            ('Хостинг', 'Инфраструктура'),
            ('Домены', 'Инфраструктура'),
            ('Farpost', 'Маркетинг'),
            ('Avito', 'Маркетинг'),
            ('Яндекс.Директ', 'Маркетинг'),
            ('Google Ads', 'Маркетинг'),
            ('SMM', 'Маркетинг'),
            ('Канцелярия', 'Офисные расходы'),
            ('Техника', 'Офисные расходы'),
            ('ПО', 'Офисные расходы'),
            ('Бухгалтер', 'Зарплата'),
            ('Разработчик', 'Зарплата'),
            ('Менеджер', 'Зарплата'),
            ('Офис', 'Аренда'),
            ('Склад', 'Аренда'),
            ('Продукт A', 'Продажи'),
            ('Продукт B', 'Продажи'),
            ('Услуги', 'Продажи'),
            ('Акции', 'Инвестиции'),
            ('Облигации', 'Инвестиции'),
            ('Банк A', 'Кредиты'),
            ('Банк B', 'Кредиты'),
            ('Дивиденды', 'Прочие доходы'),
            ('Возвраты', 'Прочие доходы'),
        ]
        subcategories = []
        for name, category_name in subcategories_data:
            category_obj = category_map.get(category_name)
            if not category_obj:
                continue
            sub, _ = Subcategory.objects.get_or_create(name=name, category=category_obj)
            subcategories.append(sub)
        return subcategories

    def create_transactions(self, statuses, types, categories, subcategories):
        start_date = datetime(2025, 1, 1).date()
        end_date = datetime(2026, 7, 9).date()
        comments = [
            'Оплата счета', 'Зарплата сотрудника', 'Покупка оборудования',
            'Оплата аренды', 'Продажа товара', 'Возврат средств',
            'Инвестиционный взнос', 'Налоговый платеж', 'Канцелярские товары',
            'Реклама', 'Хостинг и домены', 'Техническое обслуживание',
            'Транспортные расходы', 'Обучение персонала', 'Бонус сотруднику',
            'Погашение кредита', 'Проценты по кредиту', 'Дивиденды',
            'Прочие доходы', 'Прочие расходы'
        ]
        days_diff = (end_date - start_date).days
        for _ in range(200):
            random_days = random.randint(0, days_diff)
            date = start_date + timedelta(days=random_days)
            status = random.choice(statuses)
            type_obj = random.choice(types)
            available_categories = [c for c in categories if c.type == type_obj]
            if not available_categories:
                continue
            category = random.choice(available_categories)
            available_subcategories = [s for s in subcategories if s.category == category]
            if not available_subcategories:
                continue
            subcategory = random.choice(available_subcategories)
            amount = Decimal(random.randint(100, 50000)) / 100
            comment = random.choice(comments) if random.random() > 0.3 else ''
            CashFlow.objects.create(
                date=date,
                status=status,
                type=type_obj,
                category=category,
                subcategory=subcategory,
                amount=amount,
                comment=comment
            )