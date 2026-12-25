"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR el panel de administración (admin) y la función de rutas(path)
    IMPORTAR las vistas de la aplicación (views)

    DEFINIR la lista d erutas (urlpatterns)
        RUTA "admin/": panel de administración
        RUTA vacía: vista de inicio (home)
FIN
"""
from django.contrib import admin
from django.urls import path

from web import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
]