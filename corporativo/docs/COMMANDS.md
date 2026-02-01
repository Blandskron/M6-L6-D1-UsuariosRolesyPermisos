Este recorrido muestra cómo levantar una aplicación Django orientada a la gestión de usuarios, grupos y permisos, utilizando únicamente el modelo Auth y el sitio administrativo.  
No se crean carpetas manualmente: solo se usan comandos propios de Python y Django.

---

Se comienza creando un entorno virtual para aislar dependencias del sistema.

```bash
python -m venv venv
````

En Windows se activa así:

```bash
venv\Scripts\activate
```

En Linux o macOS:

```bash
source venv/bin/activate
```

---

Con el entorno activo, se instala Django.

```bash
pip install django
```

Para confirmar que quedó correctamente instalado:

```bash
django-admin --version
```

---

Luego se crea el proyecto Django.

```bash
django-admin startproject corporativo
```

Se entra al directorio del proyecto:

```bash
cd corporativo
```

---

Se crea la aplicación que contendrá toda la lógica de usuarios, roles y permisos.

```bash
python manage.py startapp usuarios
```

---

Antes de continuar, se valida que la configuración general esté correcta y que Django reconozca la aplicación.

```bash
python manage.py check
```

---

Se aplican las migraciones iniciales, que incluyen el modelo Auth (usuarios, grupos y permisos).

```bash
python manage.py makemigrations
```

```bash
python manage.py migrate
```

---

Se crea un superusuario, que tendrá acceso total al sitio administrativo.

```bash
python manage.py createsuperuser
```

Durante este paso se solicitan usuario, correo y contraseña.

---

Se levanta el servidor de desarrollo.

```bash
python manage.py runserver
```

El sitio administrativo queda disponible en:

```
http://127.0.0.1:8000/admin/
```

---

Con el proyecto en funcionamiento, se ejecuta el comando personalizado que crea los grupos corporativos y asigna permisos.

```bash
python manage.py create_roles
```

Este comando crea los roles:

* Administrador
* Supervisor
* Usuario

y asigna permisos directamente sobre el modelo `User`.

---

Para verificar el estado del sistema desde consola, se abre el shell de Django.

```bash
python manage.py shell
```

Dentro del shell:

```python
from django.contrib.auth.models import User, Group
User.objects.all()
Group.objects.all()
```

Para salir:

```python
exit()
```

---

Se ejecutan las pruebas automáticas del modelo de autenticación.

```bash
python manage.py test
```

---

Se vuelve a levantar el servidor para validar visualmente desde el panel administrativo.

```bash
python manage.py runserver
```

Desde el admin se pueden:

* Crear usuarios
* Asignarlos a grupos
* Gestionar permisos
* Activar o desactivar cuentas

---

Finalmente, se valida el control de acceso desde las vistas protegidas.

Un usuario sin permisos recibe:

```
403 Forbidden
```

Un usuario autorizado obtiene:

```
Acceso permitido
```

---

El flujo queda completo:

* Entorno virtual activo
* Django instalado
* Proyecto creado
* Aplicación de usuarios funcional
* Sitio administrativo operativo
* Superusuario creado
* Grupos y permisos definidos
* Control de acceso validado
* Pruebas ejecutadas correctamente

Este procedimiento deja la base lista para administración corporativa de usuarios usando únicamente las herramientas nativas de Django.
