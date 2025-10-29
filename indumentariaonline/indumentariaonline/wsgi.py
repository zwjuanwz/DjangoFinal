"""
WSGI config for indumentariaonline project.

Permite a Django servir tu proyecto usando WSGI.
Actualizado para Django 5.2.7.

Más información: https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

import os
from django.core.wsgi import get_wsgi_application

# Definir el settings module para Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'indumentariaonline.settings')

# WSGI application callable
application = get_wsgi_application()
