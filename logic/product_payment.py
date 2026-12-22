"""
PSEUDOCÓDIGO

INICIO
    DEFINIR clase ProductPayment
        DEFINIR constructor (product, quantity)
            SI el producto no es un Product
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR el producto como atributo privado (__product)
            SI la cantidad no es mayor que 0
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR la cantidad como atributo privado (__quantity)
            COPIAR el precio del producto como atributo privado (__price)
            COPIAR el IVA del producto como atributo privado (__vat_rate)
        
        DEFINIR propiedades de solo lectura (product, quantity, price, vat_rate)

        DEFINIR propiedades calculadas
            subtotal: DEVOLVER precio * cantidad
            vat_amount: DEVOLVER subtotal * IVA / 100
            total: DEVOLVER subtotal + vat_amount

        DEFINIR función __str__
            DEVOLVER el texto "descripción x cantidad - total €"
FIN
"""

from decimal import Decimal
import logging

from logic.product import Product

logger = logging.getLogger(__name__)


class ProductPayment:
    """Clase que representa la línea de un cobro: un producto y la cantidad que se cobra.

    Args:
        product: producto o servicio que se cobra.
        quantity: número de unidades.
    """
    
    def __init__(self, product: Product, quantity: int):
        if not isinstance(product, Product):
            logger.warning("Producto no válido: %s", product)
            raise ValueError("Es necesario introducir un producto válido")
        self.__product = product
        if quantity <= 0:
            logger.warning("Cantidad no válida: %s", quantity)
            raise ValueError(f"Cantidad no válida: {quantity}")
        self.__quantity = quantity
        self.__price = product.price
        self.__vat_rate = product.vat_rate

    @property
    def product(self) -> Product:
        return self.__product

    @property
    def quantity(self) -> int:
        return self.__quantity

    @property
    def price(self) -> Decimal:
        return self.__price

    @property
    def vat_rate(self) -> int:
        return self.__vat_rate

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

    def __str__(self) -> str:
        return f"{self.product.description} x {self.quantity} - {self.total:.2f} €"