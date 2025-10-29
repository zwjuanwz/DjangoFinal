from django.apps import AppConfig

class ShopConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'  # evita el warning de AutoField
    name = 'shop'
    verbose_name = "Tienda"  # nombre legible en el admin
