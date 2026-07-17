import os

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea el superusuario educativo si no existe'

    def handle(self, *args, **options):
        username = os.environ.get('DJANGO_SUPERUSER_USERNAME', 'admin')
        email = os.environ.get('DJANGO_SUPERUSER_EMAIL', 'admin@example.com')
        password = os.environ.get('DJANGO_SUPERUSER_PASSWORD', 'Admin12345!')
        User = get_user_model()
        user, created = User.objects.get_or_create(
            username=username,
            defaults={'email': email, 'is_staff': True, 'is_superuser': True},
        )

        if created:
            user.set_password(password)
            user.save(update_fields=['password'])
            self.stdout.write(self.style.SUCCESS(f'Superusuario creado: {username}'))
        else:
            changed_fields = []
            if not user.is_staff:
                user.is_staff = True
                changed_fields.append('is_staff')
            if not user.is_superuser:
                user.is_superuser = True
                changed_fields.append('is_superuser')
            if changed_fields:
                user.save(update_fields=changed_fields)
            self.stdout.write(f'El superusuario {username} ya existe; contraseña preservada.')
