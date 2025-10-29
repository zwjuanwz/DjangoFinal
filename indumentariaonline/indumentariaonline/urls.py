"""
Rutas principales del proyecto indumentariaonline.
Actualizado para Django 5.2.7
"""

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import TemplateView

urlpatterns = [
    # Administración
    path("admin/", admin.site.urls),

    # App principal
    path("shop/", include("shop.urls")),

    # Página de inicio temporal (puede apuntar a una vista real luego)
    path("", TemplateView.as_view(template_name="index.html"), name="home"),
]

# Servir archivos estáticos y multimedia durante desarrollo
if settings.DEBUG:
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
