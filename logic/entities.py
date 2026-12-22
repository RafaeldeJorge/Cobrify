"""
PSEUDOCÓDIGO

INICIO
    DEFINIR el patrón del NIF/CIF (TAX_ID_REGEX): letra o número, 7 dígitos y letra o número

    DEFINIR los valores de IRPF permitidos (ALLOWED_IRPF): 0 y 15

    DEFINIR excepción propia (InvalidTaxIdError)
        SE LANZA cuando un NIF/CIF no cumple el formato
    
    DEFINIR clase TaxEntity
        DEFINIR constructor (name, tax_id, address)
            GUARDAR el nombre como atributo privado (__name)
            VALIDAR el NIF/CIF (_validate_tax_id) y GUARDARLO como atributo privado (__tax_id)
            GUARDAR la dirección como atributo privado (__address)

        DEFINIR función _validate_tax_id (tax_id)
            QUITAR espacios y PASAR a mayúsculas
            SI no cumple el patrón (TAX_ID_REGEX)
                REGISTRAR un aviso en el log
                LANZAR InvalidTaxIdError
            DEVOLVER el NIF/CIF limpio
        
        DEFINIR propiedades de solo lectura (name, tax_id, address)
            DEVOLVER el valor de cada atributo privado

        DEFINIR función __str__
            DEVOLVER el texto "nombre (NIF)"
        
    DEFINIR clase Customer (TaxEntity)
        DEFINIR constructor (name, tax_id, address, type)
            LLAMAR al constructor del padre (super)
            GUARDAR el tipo de cliente como atributo privado (__type)
        DEFINIR propiedad de solo lectura (type)

    DEFINIR clase Company (TaxEntity)
        DEFINIR constructor (name, tax_id, address, type, vat_regime, default_irpf_percentage, exemption_reason)
            LLAMAR al constructor del padre (super)
            SI el IRPF no está en ALLOWED_IRPF
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR tipo, régimen de IVA, porcentaje de IRPF y motivo de exención como atributos privados
        DEFINIR propiedades de solo lectura (type, vat_regime, default_irpf_percentage, exemption_reason)
FIN
"""

import logging
import re

logger = logging.getLogger(__name__)

TAX_ID_REGEX = re.compile(r'^[A-Z0-9]\d{7}[A-Z0-9]$')
ALLOWED_IRPF = [0, 15]

class InvalidTaxIdError(Exception):
    """Excepción personalizada por NIF o CIF no válido."""


class TaxEntity:
    """Clase que representa a una entidad fiscal con NIF o CIF."""

    def __init__(self, name: str, tax_id: str, address: str):
        self.__name = name
        self.__tax_id = self._validate_tax_id(tax_id)
        self.__address = address

    @staticmethod
    def _validate_tax_id(tax_id: str) -> str:
        """Valida el NIF/CIF; si no es válido, lanza un error «InvalidTaxIdError»."""
        tax_id = tax_id.replace(" ", "").upper()
        if not TAX_ID_REGEX.match(tax_id):
            logger.warning("NIF/CIF no válido: %s", tax_id)
            raise InvalidTaxIdError(f"NIF/CIF no válido: {tax_id}")
        return tax_id

    @property
    def name(self) -> str:
        return self.__name

    @property
    def tax_id(self) -> str:
        return self.__tax_id

    @property
    def address(self) -> str:
        return self.__address

    def __str__(self) -> str:
        return f"{self.name} ({self.tax_id})"


class Customer(TaxEntity):
    """Cliente al que una empresa cobra.

    Args:
        name: nombre o razón social del cliente.
        tax_id: NIF o CIF del cliente.
        address: dirección fiscal del cliente.
        type: 'empresa' o 'autónomo'.
    """

    def __init__(self, name: str, tax_id: str, address: str, type: str):
        super().__init__(name, tax_id, address)
        self.__type = type

    @property
    def type(self) -> str:
        return self.__type


class Company(TaxEntity):
    """Empresa que recibe el cobro.

    Args:
        name: nombre o razón social de la empresa.
        tax_id: NIF o CIF de la empresa.
        address: dirección fiscal de la empresa.
        type: 'empresa' o 'autonomo'.
        vat_regime: régimen de IVA aplicable.
        default_irpf_percentage: porcentaje de IRPF que se aplica por defecto.
        exemption_reason: motivo de la exención de IVA, o None si no está exenta.
    """

    def __init__(self, name: str, tax_id: str, address: str, type: str, vat_regime: str, default_irpf_percentage: float, exemption_reason: str | None = None):
        super().__init__(name, tax_id, address)
        if default_irpf_percentage not in ALLOWED_IRPF:
            logger.warning("Porcentaje de IRPF no válido: %s", default_irpf_percentage)
            raise ValueError(f"Porcentaje de IRPF no válido: {default_irpf_percentage}")
        self.__type = type
        self.__vat_regime = vat_regime
        self.__default_irpf_percentage = default_irpf_percentage
        self.__exemption_reason = exemption_reason

    @property
    def type(self) -> str:
        return self.__type

    @property
    def vat_regime(self) -> str:
        return self.__vat_regime

    @property
    def default_irpf_percentage(self) -> float:
        return self.__default_irpf_percentage

    @property
    def exemption_reason(self) -> str | None:
        return self.__exemption_reason