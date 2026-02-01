# urls.py

from django.urls import path
from . import views

urlpatterns = [
    path('perfil/', views.perfil_usuario, name='perfil_usuario'),
    path('usuarios/', views.listar_usuarios, name='listar_usuarios'),
    path('restringido/', views.vista_restringida, name='vista_restringida'),
]
