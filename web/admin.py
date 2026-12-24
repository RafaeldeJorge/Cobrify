"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR el panel de administración de Django (admin)
    IMPORTAR los modelos de la aplicación (web/models.py)

    REGISTRAR cada modelo en el panel (admin.site.register)
FIN
"""

from django.contrib import admin

from web.models import Company, Customer, Payment, Product, ProductPayment, Profile

admin.site.register(Company)
admin.site.register(Customer)
admin.site.register(Product)
admin.site.register(Payment)
admin.site.register(ProductPayment)
admin.site.register(Profile)