import os
from unittest.mock import patch

from django.contrib.auth.models import Group, Permission, User
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse


class AuthTestCase(TestCase):
    def setUp(self):
        self.user = User.objects.create_user(
            username='usuario_test', password='password123'
        )
        self.group = Group.objects.create(name='Usuario')
        self.user.groups.add(self.group)

    def test_autenticacion(self):
        self.assertTrue(self.client.login(
            username='usuario_test', password='password123'
        ))

    def test_grupo_asignado(self):
        self.assertTrue(self.user.groups.filter(name='Usuario').exists())

    def test_inicio_y_rutas_protegidas(self):
        self.assertEqual(self.client.get(reverse('inicio')).status_code, 200)
        response = self.client.get(reverse('perfil_usuario'))
        self.assertRedirects(
            response,
            f"{reverse('admin:login')}?next={reverse('perfil_usuario')}",
        )

    def test_permiso_requerido(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse('listar_usuarios')).status_code, 403)
        self.user.user_permissions.add(Permission.objects.get(codename='view_user'))
        self.assertEqual(self.client.get(reverse('listar_usuarios')).status_code, 200)

    def test_acceso_restringido_a_personal(self):
        self.client.force_login(self.user)
        self.assertEqual(self.client.get(reverse('vista_restringida')).status_code, 403)
        self.user.is_staff = True
        self.user.save(update_fields=['is_staff'])
        self.assertEqual(self.client.get(reverse('vista_restringida')).status_code, 200)


class AdministrationTestCase(TestCase):
    def test_admin_limitado_a_personal(self):
        user = User.objects.create_user('normal', password='clave-segura-123')
        self.client.force_login(user)
        response = self.client.get(reverse('admin:index'))
        self.assertRedirects(
            response,
            f"{reverse('admin:login')}?next={reverse('admin:index')}",
        )

    def test_superusuario_accede_a_usuarios_y_grupos(self):
        user = User.objects.create_superuser(
            'admin_test', password='clave-segura-123'
        )
        self.client.force_login(user)
        self.assertEqual(self.client.get(reverse('admin:index')).status_code, 200)
        self.assertEqual(
            self.client.get(reverse('admin:auth_user_changelist')).status_code, 200
        )
        self.assertEqual(
            self.client.get(reverse('admin:auth_group_changelist')).status_code, 200
        )

    def test_create_roles_es_idempotente_y_asigna_permisos(self):
        call_command('create_roles', verbosity=0)
        call_command('create_roles', verbosity=0)
        administrador = Group.objects.get(name='Administrador')
        supervisor = Group.objects.get(name='Supervisor')
        usuario = Group.objects.get(name='Usuario')
        self.assertEqual(administrador.permissions.count(), 8)
        self.assertEqual(supervisor.permissions.count(), 3)
        self.assertEqual(usuario.permissions.count(), 1)
        self.assertTrue(
            administrador.permissions.filter(codename='change_group').exists()
        )

    @patch.dict(os.environ, {
        'DJANGO_SUPERUSER_USERNAME': 'docente',
        'DJANGO_SUPERUSER_EMAIL': 'docente@example.com',
        'DJANGO_SUPERUSER_PASSWORD': 'clave-docente-123',
    })
    def test_ensure_superuser_es_idempotente(self):
        call_command('ensure_superuser', verbosity=0)
        call_command('ensure_superuser', verbosity=0)
        user = User.objects.get(username='docente')
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)
        self.assertTrue(user.check_password('clave-docente-123'))
        self.assertEqual(User.objects.filter(username='docente').count(), 1)
