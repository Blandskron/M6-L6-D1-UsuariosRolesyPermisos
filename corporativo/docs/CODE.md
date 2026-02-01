# 📘 Sistema de Usuarios, Roles y Permisos en Django

Este documento forma parte de la documentación oficial del proyecto **Sistema de Gestión de Usuarios, Roles y Permisos Corporativos**, desarrollado con Django y basado **exclusivamente** en el uso del **sitio administrativo preconstruido** y el **modelo Auth nativo**.

El objetivo es demostrar:
- Creación y administración de usuarios
- Gestión de grupos (roles)
- Asignación de permisos
- Control de acceso
- Pruebas de autenticación y autorización

---

## 1️⃣ Comando personalizado: creación de roles y permisos

📄 **Archivo:** `usuarios/management/commands/create_roles.py`

Este comando permite crear automáticamente los **roles corporativos** (grupos) y asignarles permisos del modelo `User`.  
Se ejecuta mediante:

```bash
python manage.py create_roles
````

### Código completo

```python
# usuarios/management/commands/create_roles.py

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

            self.stdout.write(
                self.style.SUCCESS(f'Grupo creado/actualizado: {role}')
            )
```

---

## 2️⃣ Personalización del sitio administrativo de Django

📄 **Archivo:** `usuarios/admin.py`

Este archivo personaliza el **panel administrativo** para mejorar la gestión de usuarios, mostrando campos relevantes, filtros, permisos y grupos, manteniendo compatibilidad total con el modelo Auth.

### Código completo

```python
# usuarios/admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group


class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'email',
        'is_staff',
        'is_superuser',
        'is_active',
    )

    list_filter = (
        'is_staff',
        'is_superuser',
        'is_active',
        'groups',
    )

    search_fields = ('username', 'email')
    ordering = ('username',)

    fieldsets = (
        ('Credenciales', {
            'fields': ('username', 'password')
        }),
        ('Información personal', {
            'fields': ('first_name', 'last_name', 'email')
        }),
        ('Permisos', {
            'fields': (
                'is_active',
                'is_staff',
                'is_superuser',
                'groups',
                'user_permissions',
            )
        }),
        ('Fechas importantes', {
            'fields': ('last_login', 'date_joined')
        }),
    )

    readonly_fields = ('last_login', 'date_joined')


admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

admin.site.site_header = "Administración Corporativa"
admin.site.site_title = "Panel de Administración"
admin.site.index_title = "Gestión de Usuarios, Roles y Permisos"
```

---

## 3️⃣ Vistas de autenticación, permisos y control de acceso

📄 **Archivo:** `usuarios/views.py`

Estas vistas permiten:

* Validar autenticación
* Probar permisos asignados
* Controlar acceso según rol

### Código completo

```python
# usuarios/views.py

from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.core.exceptions import PermissionDenied


@login_required
def perfil_usuario(request):
    """
    Prueba de autenticación básica.
    """
    return JsonResponse({
        "username": request.user.username,
        "email": request.user.email,
        "is_staff": request.user.is_staff,
        "groups": list(request.user.groups.values_list('name', flat=True)),
    })


@permission_required('auth.view_user', raise_exception=True)
def listar_usuarios(request):
    """
    Prueba de permisos por grupo / usuario.
    """
    users = User.objects.all().values(
        'id',
        'username',
        'email',
        'is_active'
    )
    return JsonResponse(list(users), safe=False)


@login_required
def vista_restringida(request):
    """
    Control de acceso manual.
    """
    if not request.user.is_staff:
        raise PermissionDenied("Acceso restringido a personal autorizado")

    return JsonResponse({"status": "Acceso permitido"})
```

---

## 4️⃣ Rutas de la aplicación de usuarios

📄 **Archivo:** `usuarios/urls.py`

Define las rutas para probar autenticación y autorización.

### Código completo

```python
# usuarios/urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('perfil/', views.perfil_usuario, name='perfil_usuario'),
    path('usuarios/', views.listar_usuarios, name='listar_usuarios'),
    path('restringido/', views.vista_restringida, name='vista_restringida'),
]
```

---

## 5️⃣ Pruebas del modelo Auth

📄 **Archivo:** `usuarios/tests.py`

Pruebas básicas de:

* Autenticación
* Asignación de grupos

### Código completo

```python
# usuarios/tests.py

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
        self.assertTrue(
            self.user.groups.filter(name='Usuario').exists()
        )
```

---

## 6️⃣ Enrutamiento principal del proyecto

📄 **Archivo:** `corporativo/urls.py`

Conecta el sitio administrativo y la app de usuarios.

### Código completo

```python
# corporativo/urls.py

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path('admin/', admin.site.urls),
    path('usuarios/', include('usuarios.urls')),
]
```

