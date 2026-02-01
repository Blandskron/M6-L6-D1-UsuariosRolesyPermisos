# admin.py

from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User, Group


# Personalización del modelo User en el admin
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


# Registrar configuraciones
admin.site.unregister(User)
admin.site.register(User, CustomUserAdmin)

admin.site.site_header = "Administración Corporativa"
admin.site.site_title = "Panel de Administración"
admin.site.index_title = "Gestión de Usuarios, Roles y Permisos"
