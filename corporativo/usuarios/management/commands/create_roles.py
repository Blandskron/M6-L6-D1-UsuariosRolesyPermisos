# management/commands/create_roles.py

from django.core.management.base import BaseCommand
from django.contrib.auth.models import Group, Permission
from django.contrib.contenttypes.models import ContentType
from django.contrib.auth.models import User


class Command(BaseCommand):
    help = 'Crea grupos corporativos y asigna permisos'

    def handle(self, *args, **options):
        roles = {
            'Administrador': [
                'add_user',
                'change_user',
                'delete_user',
                'view_user',
            ],
            'Supervisor': [
                'view_user',
                'change_user',
            ],
            'Usuario': [
                'view_user',
            ],
        }

        content_type = ContentType.objects.get_for_model(User)

        for role, perms in roles.items():
            group, created = Group.objects.get_or_create(name=role)
            for perm in perms:
                permission = Permission.objects.get(
                    codename=perm,
                    content_type=content_type
                )
                group.permissions.add(permission)

            self.stdout.write(self.style.SUCCESS(f'Grupo creado/actualizado: {role}'))
