"""
PSEUDOCÓDIGO
INICIO
    DEFINIR clase Payment
        DEFINIR constructor (company, customer, payment_date, lines, irpf_percentage)
            SI la empresa no es un Company
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR la empresa como atributo privado (__company)
            SI el cliente no es un Customer
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR el cliente como atributo privado (__customer)
            GUARDAR la fecha de pago como atributo privado (__payment_date)
            SI la lista de líneas está vacía
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR una copia de las líneas como atributo privado (__lines)
            SI el porcentaje de IRPF no está en ALLOWED_IRPF
                REGISTRAR un aviso en el log
                LANZAR ValueError
            GUARDAR el porcentaje de IRPF como atributo privado (__irpf_percentage)

        DEFINIR propiedades de solo lectura (company, customer, payment_date, lines, irpf_percentage)

        DEFINIR propiedades calculadas
            subtotal: DEVOLVER suma de los subtotales de las líneas
            vat_amount: DEVOLVER suma del IVA de las líneas
            irpf_amount: DEVOLVER subtotal * IRPF / 100
            amount: DEVOLVER subtotal + vat_amount - irpf_amount

        DEFINIR función __str__
            DEVOLVER el texto "fecha de cobro - cliente - importe €"
FIN
"""
from datetime import date
from decimal import Decimal
import logging

from logic.entities import ALLOWED_IRPF, Company, Customer
from logic.product_payment import ProductPayment

logger = logging.getLogger(__name__)


class Payment:
    """Clase que representa un cobro ya pagado de una empresa a un cliente.

    Args:
        company: empresa que recibe el cobro.
        customer: cliente al que se le cobra.
        payment_date: fecha de cobro.
        lines: línea con los productos cobrados.
        irpf_percentage: porcentaje de IRPF (0 o 15).
    """

    def __init__(
        self, 
        company: Company,
        customer: Customer,
        payment_date: date,
        lines: list[ProductPayment],
        irpf_percentage: int,
    ):
        if not isinstance(company, Company):
            logger.warning("Empresa no válida: %s", company)
            raise ValueError("Es necesario introducir una empresa válida")
        self.__company = company
        if not isinstance(customer, Customer):
            logger.warning("Cliente no válido: %s", customer)
            raise ValueError("Es necesario introducir un cliente válido")
        self.__customer = customer
        self.__payment_date = payment_date
        if not lines:
            logger.warning("Cobro sin líneas")
            raise ValueError("El cobro debe tener al menos una línea")
        self.__lines = list(lines)
        if irpf_percentage not in ALLOWED_IRPF:
            logger.warning("Porcentaje de IRPF no válido: %s", irpf_percentage)
            raise ValueError(f"Porcentaje de IRPF no válido: {irpf_percentage}")
        self.__irpf_percentage = irpf_percentage

    @property
    def company(self) -> Company:
        return self.__company

    @property
    def customer(self) -> Customer:
        return self.__customer

    @property
    def payment_date(self) -> date:
        return self.__payment_date

    @property
    def lines(self) -> list[ProductPayment]:
        return list(self.__lines)

    @property
    def irpf_percentage(self) -> int:
        return self.__irpf_percentage

    @property
    def subtotal(self) -> Decimal:
        """Suma de las líneas sin IVA."""
        return sum(line.subtotal for line in self.lines)

    @property
    def vat_amount(self) -> Decimal:
        """Suma del IVA de las líneas."""
        return sum(line.vat_amount for line in self.lines)

    @property
    def irpf_amount(self) -> Decimal:
        """Retención del IRPF sobre el subtotal."""
        return self.subtotal * self.irpf_percentage / 100

    @property
    def amount(self) -> Decimal:
        """Importe total del cobro."""
        return self.subtotal + self.vat_amount - self.irpf_amount

    def __str__(self) -> str:
        return f"{self.payment_date:%d/%m/%Y} - {self.customer.name} - {self.amount:.2f} €"