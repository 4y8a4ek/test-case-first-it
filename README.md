# Веб-сервис ДДС
### Учёт, управление и анализ поступлений/списаний с гибкими справочниками и фильтрацией.

# Стек
1. Django 4.2 + DRF
2. PostgreSQL 15, Redis 7

3. Docker, Bootstrap 5

4. Кеширование: транзакции – 10 сек, справочники – 120 сек

# Быстрый старт (Docker)
```bash
git clone https://github.com/4y8a4ek/test-case-first-it
cd cashflow
docker-compose up -d --build
```
### Сервер → http://localhost:8000
### Автоматически: миграции + тестовые данные (200 транзакций)

# Локальный запуск
```bash
python -m venv venv
source venv/bin/activate      # или venv\Scripts\activate
pip install -r requirements.txt

# настройте PostgreSQL и Redis в settings.py
python manage.py migrate
python manage.py seed_data
python manage.py runserver
```
# Основные страницы
1. / – таблица записей с фильтрацией
2. /cashflow/new/ – создание записи
3. /cashflow/<id>/edit/ – редактирование
4. /directories/ – управление статусами, типами, категориями, подкатегориями

# API Спецификация
| Метод | Эндпоинт | Описание | Параметры (query) | Тело запроса |
| --- | --- | --- | --- | --- |
| GET | `/cashflows/` | Список записей с фильтрацией | `date_from`, `date_to`, `status`, `type`, `category`, `subcategory` (ID) | — |
| POST | `/cashflows/` | Создать запись | — | `{"date": "2025-07-10", "status": 1, "type": 2, "category": 1, "subcategory": 1, "amount": 1500.00, "comment": "..."}` |
| PUT | `/cashflows/{id}/` | Обновить запись | — | То же, что при создании |
| DELETE | `/cashflows/{id}/` | Удалить запись | — | — |
| POST | `/cashflows/import/` | Массовый импорт (массив объектов) | — | `[{"date":"...", ...}, ...]` |
| GET | `/cashflows/stats/` | Статистика для графиков | `period=day\|week\|month`, `type=1\|2` | — |
| GET | `/statuses/` | Список статусов (кеш 120 сек) | — | — |
| POST | `/statuses/` | Создать статус | — | `{"name": "..."}` |
| PUT | `/statuses/{id}/` | Обновить статус | — | `{"name": "..."}` |
| DELETE | `/statuses/{id}/` | Удалить статус | — | — |
| GET | `/types/` | Список типов (кеш 120 сек) | — | — |
| POST | `/types/` | Создать тип | — | `{"name": "..."}` |
| PUT | `/types/{id}/` | Обновить тип | — | `{"name": "..."}` |
| DELETE | `/types/{id}/` | Удалить тип | — | — |
| GET | `/categories/` | Список категорий (кеш 120 сек) | — | — |
| POST | `/categories/` | Создать категорию | — | `{"name": "...", "type": <id>}` |
| PUT | `/categories/{id}/` | Обновить категорию | — | `{"name": "...", "type": <id>}` |
| DELETE | `/categories/{id}/` | Удалить категорию | — | — |
| GET | `/subcategories/` | Список подкатегорий (кеш 120 сек) | — | — |
| POST | `/subcategories/` | Создать подкатегорию | — | `{"name": "...", "category": <id>}` |
| PUT | `/subcategories/{id}/` | Обновить подкатегорию | — | `{"name": "...", "category": <id>}` |
| DELETE | `/subcategories/{id}/` | Удалить подкатегорию | — | — |



# Скриншоты интерфейса
## Главная страница (таблица с фильтрами):
![Главная страница](screenshots/1.png)

## Создание/редактирование записи
![Создание/редактирование записи:](screenshots/2.png)

## Управление справочниками
![Управление справочниками:](screenshots/3.png)