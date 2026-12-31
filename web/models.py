"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR los modelos de Django (models)

    DEFINIR la clase abstracta de entidad fiscal (TaxEntity)
        DEFINIR nombre (name) como texto
        DEFINIR NIF/CIF (tax_id) como texto corto
        DEFINIR dirección (address) como texto
        DEFINIR tipo (type) como texto
        INDICAR que es abstracta y no crea tabla propia

        DEFINIR la validación (clean)
            SI el NIF/CIF no cumple el formato de logic/entities.py
                LANZAR error de validación

        DEFINIR el texto que la representa (__str__)
            DEVOLVER nombre y NIF/CIF
        
    DEFINIR la empresa (Company), que hereda de TaxEntity
        DEFINIR IRPF por defecto (default_irpf_percentage): 0 o 15
        DEFINIR régimen de IVA (vat_regime) como texto
        DEFINIR motivo de la exención (exemption_reason) como texto opcional

    DEFINIR el cliente (Customer), que hereda de TaxEntity
        DEFINIR la empresa a la que pertenece (company) como clave foránea

    DEFINIR clase producto (Product), que hereda de models.Model
        DEFINIR empresa (company): clave foránea a Company
        DEFINIR descripción (description): texto
        DEFINIR precio (price): decimal, mayor que 0
        DEFINIR tipo de IVA (vat_rate): valores de logic/product.py

        DEFINIR función __str__
            DEVOLVER el texto "descripción - precio €"
    
    DEFINIR clase pago (Payment), que hereda de models.Model
        DEFINIR empresa (company): clave foránea a Company
        DEFINIR cliente (customer): clave foránea a Customer
        DEFINIR fecha de cobro (payment_date): fecha
        DEFINIR porcentaje de IRPF (irpf_percentage): 0 o 15
        DEFINIR importe total (amount): decimal, lo calcula la aplicación

        DEFINIR función validar (clean)
            SI el cliente no pertenece a la empresa
                LANZAR ValidationError

        DEFINIR propiedades calculadas (subtotal, vat_amount, irpf_amount)
        
        DEFINIR función calcular importe (update_amount)
            OBTENER las líneas del cobro
            CALCULAR subtotal + IVA - IRPF
            ACTUALIZAR el importe (amount)
        
        DEFINIR función __str__
            DEVOLVER el texto "cliente - fecha - importe €"

    DEFINIR clase línea de cobro (ProductPayment), que hereda de models.Model
        DEFINIR cobro (payment): clave foránea a Payment
        DEFINIR producto (product): clave foránea a Product
        DEFINIR cantidad (quantity): entero mayor que 0
        DEFINIR precio (price): decimal, copiado del producto
        DEFINIR tipo de IVA (vat_rate): copiado del producto

        DEFINIR propiedades calculadas (subtotal, vat_amount, total)

        DEFINIR función guardar (save)
            SI la línea es nueva
                COPIAR price y vat_rate del producto
            GUARDAR la línea

    DEFINIR clase perfil (Profile), que hereda de models.Model
        DEFINIR usuario (user): relación uno a uno con User de Django
        DEFINIR empresa (company): clave foránea a Company

        DEFINIR función __str__
            DEVOLVER el texto "usuario - empresa"
FIN
"""

from decimal import Decimal

from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.core.validators import MinValueValidator
from django.db import models

from logic.entities import ALLOWED_IRPF, InvalidTaxIdError
from logic.entities import TaxEntity as LogicTaxEntity
from logic.product import ALLOWED_VAT

TYPE_CHOICES = [("empresa", "Empresa"), ("autonomo", "Autónomo")]
IRPF_CHOICES = [(value, f"{value} %") for value in ALLOWED_IRPF]
VAT_CHOICES = [(value, f"{value} %") for value in ALLOWED_VAT]


class TaxEntity(models.Model):
    """Entidad fiscal abstracta con datos comunes de empresas y clientes."""

    name = models.CharField("nombre", max_length=150)
    tax_id = models.CharField("NIF/CIF", max_length=12)
    address = models.CharField("dirección", max_length=255)
    type = models.CharField("tipo", max_length=20, choices=TYPE_CHOICES)

    class Meta:
        abstract = True

    def clean(self) -> None:
        """Valida y limpia el NIF/CIF con la regla de la lógica de negocio.
        
        Raises:
            ValidationError: si el NIF/CIF no cumple el formato.
        """
        super().clean()
        try:
            self.tax_id = LogicTaxEntity.validate_tax_id(self.tax_id)
        except InvalidTaxIdError as error:
            raise ValidationError({"tax_id": str(error)}) from error

    def __str__(self) -> str:
        """Devuelve el nombre y el NIF/CIF."""
        return f"{self.name} ({self.tax_id})"


class Company(TaxEntity):
    """Empresa que recibe los cobros."""

    vat_regime = models.CharField("régimen de IVA", max_length=50)
    default_irpf_percentage = models.IntegerField(
        "IRPF por defecto", choices=IRPF_CHOICES, default=0
    )
    exemption_reason = models.CharField(
        "motivo de exención", max_length=255, blank=True
    )

    class Meta:
        verbose_name = "empresa"
        verbose_name_plural = "empresas"


class Customer(TaxEntity):
    """Cliente al que una empresa cobra."""

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="customers",
        verbose_name="empresa",
    )

    class Meta:
        verbose_name = "cliente"
        verbose_name_plural = "clientes"


class Product(models.Model):
    """Producto o servicio que una empresa puede incluir en un cobro."""

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="products",
        verbose_name="empresa",
    )
    description = models.CharField("descripción", max_length=255)
    price = models.DecimalField(
        "precio",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )
    vat_rate = models.IntegerField(
        "tipo de IVA", choices=VAT_CHOICES, default=21
    )

    class Meta:
        verbose_name = "producto"
        verbose_name_plural = "productos"

    def __str__(self) -> str:
        """Devuelve la descripción y el precio."""
        return f"{self.description} - {self.price:.2f} €"


class Payment(models.Model):
    """Cobro ya pagado de una empresa a un cliente."""

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="payments",
        verbose_name="empresa",
    )
    customer = models.ForeignKey(
        Customer,
        on_delete=models.PROTECT,
        related_name="payments",
        verbose_name="cliente",
    )
    payment_date = models.DateField("fecha de cobro")
    irpf_percentage = models.IntegerField(
        "IRPF", choices=IRPF_CHOICES, default=0
    )
    amount = models.DecimalField(
        "importe total",
        max_digits=12,
        decimal_places=2,
        default=Decimal("0.00"),
        editable=False,
    )

    class Meta:
        verbose_name = "cobro"
        verbose_name_plural = "cobros"

    def clean(self) -> None:
        """Comprueba que el cliente pertenece a la empresa del cobro.
        
        Raises:
            ValidationError: si el cliente es de otra empresa.
        """
        super().clean()
        if self.customer_id and self.company_id:
            if self.customer.company_id != self.company_id:
                raise ValidationError("El cliente no pertenece a la empresa")

    @property
    def subtotal(self) -> Decimal:
        """Suma de las líneas sin IVA."""
        return sum(line.subtotal for line in self.lines.all())

    @property
    def vat_amount(self) -> Decimal:
        """Suma del IVA de las líneas."""
        return sum(line.vat_amount for line in self.lines.all())

    @property
    def irpf_amount(self) -> Decimal:
        """Importe del IRPF que se resta."""
        return self.subtotal * self.irpf_percentage / 100

    def update_amount(self) -> None:
        """Calcula el importe total a partir de las líneas y lo guarda."""
        total = self.subtotal + self.vat_amount - self.irpf_amount
        self.amount = round(total, 2)
        self.save()

    def __str__(self) -> str:
        """Devuelve el cliente, la fecha y el importe."""
        return (
            f"{self.customer.name} - {self.payment_date:%d/%m/%Y}"
            f" - {self.amount:.2f} €"
        )


class ProductPayment(models.Model):
    """Línea de un cobro: un producto y la cantidad que se cobra."""

    payment = models.ForeignKey(
        Payment,
        on_delete=models.CASCADE,
        related_name="lines",
        verbose_name="cobro",
    )
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="lines",
        verbose_name="producto",
    )
    quantity = models.IntegerField(
        "cantidad", default=1, validators=[MinValueValidator(1)]
    )
    price = models.DecimalField(
        "precio", max_digits=10, decimal_places=2, editable=False
    )
    vat_rate = models.IntegerField("tipo de IVA", editable=False)

    class Meta:
        verbose_name = "línea de cobro"
        verbose_name_plural = "líneas de cobro"

    @property
    def subtotal(self) -> Decimal:
        """Importe de la línea sin IVA."""
        return self.price * self.quantity

    @property
    def vat_amount(self) -> Decimal:
        """Importe del IVA de la línea."""
        return self.subtotal * self.vat_rate / 100

    @property
    def total(self) -> Decimal:
        """Importe de la línea con IVA."""
        return self.subtotal + self.vat_amount

    def save(self, *args, **kwargs) -> None:
        """Copia el precio y el IVA del producto si la línea es nueva."""
        if not self.pk:
            self.price = self.product.price
            self.vat_rate = self.product.vat_rate
        super().save(*args, **kwargs)

    def __str__(self) -> str:
        """Devuelve el producto, la cantidad y el total."""
        return f"{self.product.description} x {self.quantity} - {self.total:.2f} €"


class Profile(models.Model):
    """Perfil que une a un usuario de Django con su empresa."""

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name="profile",
        verbose_name="usuario",
    )
    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE,
        related_name="profiles",
        verbose_name="empresa",
    )

    class Meta:
        verbose_name = "perfil"
        verbose_name_plural = "perfiles"

    def __str__(self) -> str:
        """Devuelve el usuario y la empresa."""
        return f"{self.user} - {self.company.name}"