"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR el panel de administración (admin) y la función de rutas(path)
    IMPORTAR las vistas de la aplicación (views)

    DEFINIR la lista d erutas (urlpatterns)
        RUTA "admin/": panel de administración
        RUTA vacía: vista de inicio (home)
        RUTA "login/": inicio de sesión (LoginView)
        RUTA "logout/": cierre de sesión (LogoutView)
        RUTA "register/": registro de usuarios (register)
        RUTA "company/create/": datos de la empresa (company_create)
FIN
"""
from django.contrib import admin
from django.contrib.auth import views as auth_views
from django.urls import path

from web import views

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", views.home, name="home"),
    path("login/", auth_views.LoginView.as_view(template_name="registration/login.html"),
         name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path("register/", views.register, name="register"),
    path("company/create/", views.company_create, name="company_create"),
]