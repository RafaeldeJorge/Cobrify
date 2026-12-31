"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR el panel de administración (admin) y la función de rutas (path)
    IMPORTAR las vistas de la aplicación (views)

    DEFINIR la lista de rutas (urlpatterns)
        RUTA "admin/": panel de administración
        RUTA vacía: vista de inicio (home)
        RUTA "login/": inicio de sesión (LoginView)
        RUTA "logout/": cierre de sesión (LogoutView)
        RUTA "register/": registro de usuarios (register)
        RUTA "company/create/": datos de la empresa (company_create)
        RUTA "customers/": lista de clientes (customer_list)
        RUTA "customers/create/": crear cliente (customer_create)
        RUTA "customers/<pk>/edit/": modificar cliente (customer_update)
        RUTA "customers/<pk>/delete/": borrar cliente (customer_delete)
        RUTA "products/": lista de productos (product_list)
        RUTA "products/create/": crear producto (product_create)
        RUTA "products/<pk>/edit/": modificar producto (product_update)
        RUTA "products/<pk>/delete/": borrar producto (product_delete)
        RUTA "payments/": lista de cobros (payment_list)
        RUTA "payments/create/": crear cobro (payment_create)
        RUTA "payments/<pk>/": ver cobro y añadir productos (payment_detail)
        RUTA "payments/<pk>/edit/": modificar cobro (payment_update)
        RUTA "payments/<pk>/delete/": borrar cobro (payment_delete)
        RUTA "lines/<pk>/delete/": quitar producto de un cobro (line_delete)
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
    path("customers/", views.customer_list, name="customer_list"),
    path("customers/create/", views.customer_create, name="customer_create"),
    path("customers/<int:pk>/edit/", views.customer_update, name="customer_update"),
    path("customers/<int:pk>/delete/", views.customer_delete, name="customer_delete"),
    path("products/", views.product_list, name="product_list"),
    path("products/create/", views.product_create, name="product_create"),
    path("products/<int:pk>/edit/", views.product_update, name="product_update"),
    path("products/<int:pk>/delete/", views.product_delete, name="product_delete"),
    path("payments/", views.payment_list, name="payment_list"),
    path("payments/create/", views.payment_create, name="payment_create"),
    path("payments/<int:pk>/", views.payment_detail, name="payment_detail"),
    path("payments/<int:pk>/edit/", views.payment_update, name="payment_update"),
    path("payments/<int:pk>/delete/", views.payment_delete, name="payment_delete"),
    path("lines/<int:pk>/delete/", views.line_delete, name="line_delete"),
]