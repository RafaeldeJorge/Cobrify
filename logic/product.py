"""
PSEUDOCÓDIGO

INICIO
    DEFINIR los valores de IVA permitidos (ALLOWED_VAT): 21, 10, 4 y 0
    
    DEFINIR clase Product
        DEFINIR constructor (description, price, vat_rate)
            SI la descripción está vacía
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR la descripción como atributo privado (__description)
            SI el precio no es mayor que 0
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR el precio como atributo privado (__price)
            SI el porcentaje no está en ALLOWED_VAT
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR el porcentaje de IVA como atributo privado (__vat_rate)

        DEFINIR propiedades de solo lectura (description, price, vat_rate)

        DEFINIR función __str__
            DEVOLVER el texto "descripción - precio €"
FIN     
"""

from decimal import Decimal
import logging

logger = logging.getLogger(__name__)

ALLOWED_VAT = [21, 10, 4, 0]


class Product:
    """Clase que representa los productos o servicios que una empresa puede incluir en un cobro.
    
    Args:
        description: descripción del producto o servicio.
        price: precio unitario sin IVA.
        vat_rate: porcentaje de IVA (21, 10, 4 o 0).
    """

    def __init__(self, description: str, price: Decimal, vat_rate: int):
        if not description.strip():
            logger.warning("Descripción vacía")
            raise ValueError("La descripción no puede estar vacía")
        self.__description = description
        if price <= 0:
            logger.warning("Precio no válido: %s", price)
            raise ValueError(f"Precio no válido: {price}")
        self.__price = Decimal(price)
        if vat_rate not in ALLOWED_VAT:
            logger.warning("Porcentaje de IVA no válido: %s", vat_rate)
            raise ValueError(f"Porcentaje de IVA no válido: {vat_rate}")
        self.__vat_rate = vat_rate

    @property
    def description(self) -> str:
        return self.__description

    @property
    def price(self) -> Decimal:
        return self.__price

    @property
    def vat_rate(self) -> int:
        return self.__vat_rate

    def __str__(self) -> str:
        return f"{self.description} - {self.price:.2f} €"