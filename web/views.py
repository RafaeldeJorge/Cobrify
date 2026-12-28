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
        SI el usuario ha enviado el formlario (POST)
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
            SI los datos son son válidos
                GUARDAR la empresa
                CREAR el perfil que une al usuario con la empresa
                REDIRIGIR a la página de inicio
            SINO
                CREAR un formulario vacío
            DEVOLVER la plantilla company_form.html con el formulario
FIN
"""

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render

from web.forms import CompanyForm
from web.models import Profile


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
