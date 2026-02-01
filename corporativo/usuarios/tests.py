# tests.py

from django.test import TestCase
from django.contrib.auth.models import User, Group


class AuthTestCase(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            username='usuario_test',
            password='password123'
        )

        self.group = Group.objects.create(name='Usuario')
        self.user.groups.add(self.group)

    def test_autenticacion(self):
        login = self.client.login(
            username='usuario_test',
            password='password123'
        )
        self.assertTrue(login)

    def test_grupo_asignado(self):
        self.assertTrue(self.user.groups.filter(name='Usuario').exists())
