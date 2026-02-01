Este proyecto muestra cómo implementar un sistema de gestión de usuarios, roles y permisos utilizando exclusivamente las herramientas nativas de Django.  
La aplicación está pensada para entornos académicos y corporativos donde se requiere comprender y operar el modelo Auth y el sitio administrativo sin personalizaciones innecesarias ni dependencias externas.

La base del sistema es el modelo de autenticación de Django, apoyado por el panel administrativo para la creación y gestión de usuarios, grupos y permisos, junto con un comando personalizado que automatiza la definición de roles corporativos.

---

Estructura general del proyecto:

corporativo/  
├── corporativo/  
│   ├── settings.py  
│   ├── urls.py  
│   ├── asgi.py  
│   └── wsgi.py  
├── usuarios/  
│   ├── admin.py  
│   ├── views.py  
│   ├── urls.py  
│   ├── tests.py  
│   └── management/commands/create_roles.py  
├── db.sqlite3  
└── manage.py  

---

La aplicación utiliza los siguientes conceptos clave:

- Modelo Auth de Django (User, Group, Permission)
- Sitio administrativo preconstruido
- Gestión de roles mediante grupos
- Asignación de permisos por usuario o grupo
- Control de acceso a vistas protegidas
- Pruebas básicas de autenticación y autorización

---

Flujo de uso recomendado:

1. Crear y activar un entorno virtual
2. Instalar Django
3. Crear el proyecto y la aplicación
4. Aplicar migraciones del modelo Auth
5. Crear un superusuario
6. Ejecutar el servidor
7. Acceder al panel administrativo
8. Ejecutar el comando create_roles
9. Crear usuarios y asignarles grupos
10. Probar accesos y permisos desde vistas protegidas
11. Ejecutar las pruebas automáticas

---

Roles definidos por defecto:

- Administrador  
  Acceso completo a la gestión de usuarios y permisos.

- Supervisor  
  Acceso de lectura y modificación de usuarios.

- Usuario  
  Acceso limitado a visualización.

Estos roles se crean automáticamente mediante el comando personalizado `create_roles`.

---

Puntos importantes a considerar:

- No se utiliza un modelo de usuario personalizado.
- Toda la administración se realiza desde el panel de Django.
- Los permisos se asignan usando el sistema nativo.
- El proyecto está diseñado para ser claro, estable y fácil de auditar.
- El código prioriza legibilidad y coherencia sobre abstracciones avanzadas.
