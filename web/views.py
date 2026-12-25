"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR la función que genera las páginas (render)

    DEFINIR vista de inicio (home)
        DEVOLVER la plantilla home.html
FIN
"""

from django.shortcuts import render


def home(request):
    """Muestra la página de inicio."""
    return render(request, "home.html")