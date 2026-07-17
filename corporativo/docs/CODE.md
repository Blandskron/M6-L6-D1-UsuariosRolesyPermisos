# Guía del código

- `corporativo/settings.py`: activa admin, auth, sesiones, mensajes, estáticos,
  SQLite y la aplicación `usuarios`.
- `corporativo/urls.py`: publica `/admin/`, la página inicial y las rutas de prueba.
- `usuarios/admin.py`: extiende `UserAdmin`; el `GroupAdmin` nativo permanece activo.
- `usuarios/management/commands/create_roles.py`: crea grupos y sincroniza permisos.
- `usuarios/management/commands/ensure_superuser.py`: inicialización idempotente.
- `usuarios/views.py`: ejemplos de `login_required`, `permission_required` y 403.
- `usuarios/tests.py`: cubre login, grupos, permisos, limitación del admin, rutas,
  comandos repetibles y acceso de superusuario a usuarios y grupos.

No se define un modelo propio porque el objetivo es aprender y operar el modelo
`django.contrib.auth.models.User` provisto por Django.
