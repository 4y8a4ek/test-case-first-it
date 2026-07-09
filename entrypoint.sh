#!/bin/sh
set -e

python manage.py migrate
python manage.py seed_data  # если файл seed_data существует
exec python manage.py runserver 0.0.0.0:8000