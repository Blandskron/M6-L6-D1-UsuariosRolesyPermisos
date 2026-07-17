# Comandos de evaluación

Desde la raíz, la ejecución recomendada es:

```bash
docker compose up --build
```

El contenedor ejecuta automáticamente, y en este orden:

```bash
python manage.py migrate --noinput
python manage.py create_roles
python manage.py ensure_superuser
python manage.py runserver 0.0.0.0:8000
```

Todos los comandos de inicialización se pueden repetir sin duplicar datos ni
generar errores. Para una revisión manual dentro de `corporativo/`:

```bash
python manage.py check
python manage.py migrate
python manage.py test
python manage.py createsuperuser
```

El comando `createsuperuser` demuestra el flujo interactivo estándar de Django;
`ensure_superuser` automatiza ese requisito para Docker.
