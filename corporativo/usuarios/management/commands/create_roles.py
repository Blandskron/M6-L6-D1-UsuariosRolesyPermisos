from django.contrib.auth.models import Group, Permission
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = 'Crea grupos educativos y asigna permisos de usuarios y grupos'

    def handle(self, *args, **options):
        roles = {
            'Administrador': {
                'user': ('add', 'change', 'delete', 'view'),
                'group': ('add', 'change', 'delete', 'view'),
            },
            'Supervisor': {
                'user': ('change', 'view'),
                'group': ('view',),
            },
            'Usuario': {'user': ('view',)},
        }

        for role, model_actions in roles.items():
            group, _ = Group.objects.get_or_create(name=role)
            codenames = [
                f'{action}_{model}'
                for model, actions in model_actions.items()
                for action in actions
            ]
            permissions = Permission.objects.filter(
                content_type__app_label='auth', codename__in=codenames
            )
            if permissions.count() != len(codenames):
                raise RuntimeError(f'No se encontraron todos los permisos para {role}')

            group.permissions.set(permissions)
            self.stdout.write(self.style.SUCCESS(f'Grupo creado/actualizado: {role}'))
