#!/bin/sh
set -e

python manage.py migrate --noinput
python manage.py create_roles
python manage.py ensure_superuser

exec python manage.py runserver 0.0.0.0:8000
