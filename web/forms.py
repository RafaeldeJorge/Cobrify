"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR los formularios de Django (forms)
    IMPORTAR los modelos (Company, Customer, Payment, Product, ProductPayment)

    DEFINIR formulario de empresa (CompanyForm), que hereda de ModelForm
        INDICAR el modelo (Company)
        INDICAR los campos que rellena el usuario (fields)
    
    DEFINIR formulario de cliente (CustomerForm), que hereda de ModelForm
        INDICAR el modelo (Customer)
        INDICAR los campos que rellena el usuario (fields)
    
    DEFINIR formulario de producto (ProductForm), que hereda de ModelForm
        INDICAR el modelo (Product)
        INDICAR los campos que rellena el usuario (fields)
    
    DEFINIR formulario de cobro (PaymentForm), que hereda de ModelForm
        INDICAR el modelo (Payment)
        INDICAR los campos que rellena el usuario (fields)
        MOSTRAR la fecha como un calendario (widgets)
    
    DEFINIR formulario de línea (ProductPaymentForm), que hereda de ModelForm
        INDICAR el modelo (ProductPayment)
        INDICAR los campos qe rellena el usuario (fields)
FIN
"""

from django import forms

from web.models import Company, Customer, Payment, Product, ProductPayment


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
        fields = [
            "name", 
            "tax_id",
            "address",
            "type",
        ]


class ProductForm(forms.ModelForm):
    """Formulario con los datos de un producto."""

    class Meta:
        model = Product
        fields = [
            "description",
            "price",
            "vat_rate",
        ]


class PaymentForm(forms.ModelForm):
    """Formulario con los datos de un cobro."""

    class Meta:
        model = Payment
        fields = ["customer", "payment_date", "irpf_percentage"]
        widgets = {
            "payment_date": forms.DateInput(
                format="%Y-%m-%d", attrs={"type": "date"}
            ),
        }


class ProductPaymentForm(forms.ModelForm):
    """Formulario con una línea de un cobro."""

    class Meta:
        model = ProductPayment
        fields = ["product", "quantity"]