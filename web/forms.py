"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR los formularios de Django (forms)
    IMPORTAR el modelo de empresa (Company)

    DEFINIR formulario de empresa (CompanyForm), que hereda de ModelForm
        INDICAR el modelo (Company)
        INDICAR los campos que rellena el usuario (fields)
    
    DEFINIR formulario de cliente (CustomerForm), que hereda de ModelForm
        INDICAR el modelo (Customer)
        INDICAR los campos que rellena el usuario (fields)
FIN
"""

from django import forms

from web.models import Company, Customer


class CompanyForm(forms.ModelForm):
    """Formulario con los datos de la empresa."""

    class Meta:
        model = Company
        fields = [
            "name",
            "tax_id",
            "address",
            "type",
            "vat_regime",
            "default_irpf_percentage",
            "exemption_reason",
        ]


class CustomerForm(forms.ModelForm):
    """Formulario con los datos de un cliente."""

    class Meta:
        model = Customer
        fields = ["name", 
            "tax_id",
            "address",
            "type",
        ]