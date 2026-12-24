"""
PSEUDOCÓDIGO

INICIO
    CONFIGURAR el log que muestre los avisos por consola (basicConfig)
    DEFINIR función main
        INTENTAR
            CREAR una empresa de ejemplo (Company)
            CREAR un cliente de ejemplo (Customer)
            MOSTRAR la empresa y el cliente por consola
            CREAR un producto de ejemplo (Product)
            CREAR una línea de cobro con 2 unidades (ProductPayment)
            CREAR un cobro con esa línea (Payment)
            MOSTRAR la línea y el cobro por consola
            CREAR un cliente con un NIF/CIF incorrecto
        CAPTURAR InvalidTaxIdError
            MOSTRAR el mensaje del error
        CAPTURAR TypeError o ValueError
            MOSTRAR el mensaje del error
    SI el archivo se ejecuta directamente / EJECUTAR main
FIN
"""

from datetime import date
from decimal import Decimal
import logging

from logic.entities import Company, Customer, InvalidTaxIdError
from logic.payment import Payment
from logic.product import Product
from logic.product_payment import ProductPayment

logging.basicConfig(level=logging.INFO)

def main():
    """Prueba la lógica de Cobrify por consola."""
    try:
        company = Company("Mi Empresa SL", "B12345678", "Calle Serrano 1, Madrid", "empresa", "general", 15)
        customer = Customer("Cliente SA", "a87654321", "Av. Ramón y Cajal 5, Sevilla", "empresa")
        print(company)
        print(customer)

        product = Product("Diseño web", Decimal("500"), 21)
        line = ProductPayment(product, 2)
        payment = Payment(company, customer, date.today(), [line], company.default_irpf_percentage)
        print(line)
        print(payment)

        Customer("Malo", "123", "Sin dirección", "autónomo")
    except InvalidTaxIdError as error:
        print(f"Error de NIF/CIF: {error}")
    except (TypeError, ValueError) as error:
        print(f"Error en los datos: {error}")

if __name__ == "__main__":
    main()