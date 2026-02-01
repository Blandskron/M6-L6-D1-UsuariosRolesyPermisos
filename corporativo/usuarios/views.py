# views.py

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
