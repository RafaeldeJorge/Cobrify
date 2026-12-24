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
FIN
"""

from django.core.exceptions import ValidationError
from django.db import models

from logic.entities import ALLOWED_IRPF, InvalidTaxIdError
from logic.entities import TaxEntity as LogicTaxEntity

TYPE_CHOICES = [("empresa", "Empresa"), ("autonomo", "Autónomo")]
IRPF_CHOICES = [(value, f"{value} %") for value in ALLOWED_IRPF]


class TaxEntity(models.Model):
    """Entidad fiscal abstracta con los datos comunes de empresas y clientes."""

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
    default_irpf_percentage = models.PositiveSmallIntegerField(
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