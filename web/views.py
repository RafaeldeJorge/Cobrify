"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR la función que inicia sesión (login)
    IMPORTAR el control de acceso (login_required)
    IMPORTAR el formulario de registro de Django (UserCreationForm)
    IMPORTAR las funciones que redirigen y generan páginas (redirect, render)
    IMPORTAR el formulario de empresa (CompanyForm) y el perfil (Profile)

    DEFINIR vista de inicio (home)
        SI el usuario ha iniciado sesión y no tiene perfil
            REDIRIGIR al formulario de empresa
        DEVOLVER la plantilla home.html
    
    DEFINIR vista de registro (register)
        SI el usuario ha enviado el formulario (POST)
            OBTENER los datos enviados
            SI los datos son válidos
                GUARDAR el usuario
                INICIAR su sesión
                REDIRIGIR a la página de inicio
        
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla register.html con el formulario
    
    DEFINIR vista de crear empresa (company_create), solo con sesión iniciada
        SI el usuario ya tiene el perfil
            REDIRIGIR a la página de inicio
        SI el usuario ha enviado el formulario (POST)
            OBTENER los datos enviados
            SI los datos son válidos
                GUARDAR la empresa
                CREAR el perfil que une al usuario con la empresa
                REDIRIGIR a la página de inicio
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla company_form.html con el formulario

    DEFINIR vista de lista de clientes (customer_list), solo con sesión iniciada
        OBTENER la empresa del usuario (company)
        OBTENER los clientes de esa empresa (customers)
        DEVOLVER la plantilla customer_list.html con los clientes
    
    DEFINIR vista de crear cliente (customer_create), solo con sesión iniciada
        OBTENER la empresa del usuario
        SI el usuario ha enviado el formulario (POST)
            SI los datos son válidos
                ASIGNAR la empresa al cliente
                GUARDAR el cliente
                REDIRIGIR a la lista de clientes
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla customer_form.html con el formulario

    DEFINIR vista de modificar cliente (customer_update), solo con sesión iniciada
        OBTENER la empresa del usuario y el cliente (customer)
        SI el usuario ha enviado el formulario (POST)
            SI los datos son válidos
                ACTUALIZAR el cliente
                REDIRIGIR a la lista de clientes
        SINO
            CREAR un formulario con los datos del cliente
        DEVOLVER la plantilla customer_form.html con el formulario

    DEFINIR lista de borrar cliente (customer_delete), solo con sesión iniciada
        OBTENER la empresa del usuario y el cliente
        COMPROBAR si el cliente tiene cobros (has_payments)
        SI el usuario ha confirmado (POST) y no tiene cobros
            BORRAR el cliente
            REDIRIGIR a la lista de clientes
        DEVOLVER la plantilla customer_confirm_delete.html
FIN
"""

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import get_object_or_404, redirect, render

from web.forms import CompanyForm, CustomerForm
from web.models import Company, Customer, Profile


def home(request):
    """Muestra la página de inicio."""
    if request.user.is_authenticated:
        if not Profile.objects.filter(user=request.user).exists():
            return redirect("company_create")
    return render(request, "home.html")

def register(request):
    """Registra un usuario nuevo e inicia su sesión."""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})

@login_required
def company_create(request):
    """Guarda la empresa del usuario y la une a su perfil."""
    if Profile.objects.filter(user=request.user).exists():
        return redirect("home")
    if request.method == "POST":
        form = CompanyForm(request.POST)
        if form.is_valid():
            company = form.save()
            Profile.objects.create(user=request.user, company=company)
            return redirect("home")
    else:
        form = CompanyForm()
    return render(request, "company/company_form.html", {"form": form})

@login_required
def customer_list(request):
    """Muestra los clientes de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    customers = Customer.objects.filter(company=company)
    return render(request, "customer/customer_list.html", {"customers": customers})

@login_required
def customer_create(request):
    """Crea un cliente en la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save(commit=False)
            customer.company = company
            customer.save()
            return redirect("customer_list")
    else:
        form = CustomerForm()
    return render(request, "customer/customer_form.html", {"form": form})

@login_required
def customer_update(request, pk):
    """Modifica un cliente de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    customer = get_object_or_404(Customer, pk=pk, company=company)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect("customer_list")
    else:
        form = CustomerForm(instance=customer)
    return render(request, "customer/customer_form.html", {"form": form})

@login_required
def customer_delete(request, pk):
    """Borra un cliente de la empresa del usuario si no tiene cobros."""
    company = get_object_or_404(Company, profiles__user=request.user)
    customer = get_object_or_404(Customer, pk=pk, company=company)
    has_payments = customer.payments.exists()
    if request.method == "POST" and not has_payments:
        customer.delete()
        return redirect("customer_list")
    return render(request, "customer/customer_confirm_delete.html", {"customer": customer, "has_payments": has_payments})