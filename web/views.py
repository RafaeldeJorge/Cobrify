"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR la función que inicia sesión (login)
    IMPORTAR el formulario de registro de Django (UserCreationForm)
    IMPORTAR las funciones que redirigen y generan páginas (redirect, render)

    DEFINIR vista de inicio (home)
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
FIN
"""

from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def home(request):
    """Muestra la página de inicio."""
    return render(request, "home.html")

def register(request):
    """Register un usuario nuevo e inicia su sesión."""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})