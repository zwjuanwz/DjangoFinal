"""
Rutas de la app 'shop'.
Actualizado para Django 5.2.7
"""

from django.urls import path
from . import views

app_name = "shop"  # permite usar namespacing en templates: {% url 'shop:index' %}

urlpatterns = [
    path("", views.index, name="index"),
    path("contacto/", views.contacto, name="contacto"),  # siempre poner '/' al final para consistencia
]
