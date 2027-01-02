"""
PSEUDOCÓDIGO

INICIO
    IMPORTAR el registro de mensajes (logging)
    IMPORTAR la función que inicia sesión (login)
    IMPORTAR el control de acceso (login_required, permission_required)
    IMPORTAR los grupos de usuarios (Group)
    IMPORTAR el formulario de registro de Django (UserCreationForm)
    IMPORTAR las funciones que redirigen y generan páginas (redirect, render)
    IMPORTAR los formularios (CompanyForm, CustomerForm, PaymentForm,
        ProductForm, ProductPaymentForm)
    IMPORTAR los modelos (Company, Customer, Payment, Product,
        ProductPayment, Profile)

    DEFINIR vista de inicio (home)
        SI el usuario ha iniciado sesión y no tiene perfil
            REDIRIGIR al formulario de empresa
        DEVOLVER la plantilla home.html

    DEFINIR vista de registro (register)
        SI el usuario ha enviado el formulario (POST)
            OBTENER los datos enviados
            SI los datos son válidos
                GUARDAR el usuario
                AÑADIR el usuario al grupo "Empresas"
                INICIAR su sesión
                ESCRIBIR en el log
                REDIRIGIR a la página de inicio
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla register.html con el formulario

    DEFINIR vista de crear empresa (company_create), solo con sesión iniciada
        SI el usuario ya tiene el perfil
            REDIRIGIR a la página de inicio
        SI el usuario ha enviado el formulario (POST)
            OBTENER los datos enviados
            SI los datos son válidos
                GUARDAR la empresa
                CREAR el perfil que une al usuario con la empresa
                ESCRIBIR en el log
                REDIRIGIR a la página de inicio
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla company_form.html con el formulario

    DEFINIR vista de lista de clientes (customer_list), con sesión y permiso
        OBTENER la empresa del usuario (company)
        OBTENER los clientes de esa empresa (customers)
        DEVOLVER la plantilla customer_list.html con los clientes

    DEFINIR vista de crear cliente (customer_create), con sesión y permiso
        OBTENER la empresa del usuario
        SI el usuario ha enviado el formulario (POST)
            SI los datos son válidos
                ASIGNAR la empresa al cliente
                GUARDAR el cliente
                ESCRIBIR en el log
                REDIRIGIR a la lista de clientes
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla customer_form.html con el formulario

    DEFINIR vista de modificar cliente (customer_update), con sesión y permiso
        OBTENER la empresa del usuario y el cliente (customer)
        SI el usuario ha enviado el formulario (POST)
            SI los datos son válidos
                ACTUALIZAR el cliente
                REDIRIGIR a la lista de clientes
        SINO
            CREAR un formulario con los datos del cliente
        DEVOLVER la plantilla customer_form.html con el formulario

    DEFINIR vista de borrar cliente (customer_delete), con sesión y permiso
        OBTENER la empresa del usuario y el cliente
        COMPROBAR si el cliente tiene cobros (has_payments)
        SI el usuario ha confirmado (POST) y no tiene cobros
            BORRAR el cliente
            ESCRIBIR en el log
            REDIRIGIR a la lista de clientes
        DEVOLVER la plantilla customer_confirm_delete.html

    DEFINIR vista de la lista de productos (product_list), con sesión y permiso
        OBTENER la empresa del usuario (company)
        OBTENER los productos de la empresa (products)
        DEVOLVER la plantilla product_list.html con los productos

    DEFINIR vista de crear producto (product_create), con sesión y permiso
        OBTENER la empresa del usuario
        SI el usuario ha enviado el formulario (POST)
            SI los datos son válidos
                ASIGNAR la empresa al producto
                GUARDAR el producto
                ESCRIBIR en el log
                REDIRIGIR a la lista de productos
        SINO
            CREAR un formulario vacío
        DEVOLVER la plantilla product_form.html con el formulario

    DEFINIR vista de modificar producto (product_update), con sesión y permiso
        OBTENER la empresa del usuario (company) y el producto (product)
        SI el usuario ha enviado el formulario (POST)
            SI los datos son válidos
                ACTUALIZAR el producto
                REDIRIGIR a la lista de productos
        SINO
            CREAR un formulario con los datos del producto
        DEVOLVER la plantilla product_form.html con el formulario

    DEFINIR vista de borrar producto (product_delete), con sesión y permiso
        OBTENER la empresa del usuario (company) y el producto (product)
        COMPROBAR si el producto aparece en algún cobro (has_payments)
        SI el usuario ha confirmado (POST) y no aparece en ningún cobro
            BORRAR el producto
            ESCRIBIR en el log
            REDIRIGIR a la lista de productos
        DEVOLVER la plantilla product_confirm_delete.html

    DEFINIR vista de lista de cobros (payment_list), con sesión y permiso
        OBTENER la empresa del usuario (company)
        OBTENER los cobros de esa empresa (payments)
        DEVOLVER la plantilla payment_list.html con los cobros

    DEFINIR vista de crear cobro (payment_create), con sesión y permiso
        OBTENER la empresa del usuario
        CREAR el formulario con los datos enviados o con el IRPF por defecto
        LIMITAR los clientes a los de la empresa
        SI el usuario ha enviado el formulario (POST) y es válido
            ASIGNAR la empresa al cobro
            GUARDAR el cobro
            ESCRIBIR en el log
            REDIRIGIR a la página del cobro
        DEVOLVER la plantilla payment_form.html con el formulario

    DEFINIR vista de un cobro (payment_detail), con sesión y permiso
        OBTENER la empresa del usuario y el cobro (payment)
        CREAR el formulario para añadir un producto
        LIMITAR los productos a los de la empresa
        SI el usuario ha enviado el formulario (POST) y es válido
            ASIGNAR el cobro a la línea (line)
            GUARDAR la línea
            CALCULAR el importe del cobro (update_amount)
            REDIRIGIR a la página del cobro
        DEVOLVER la plantilla payment_detail.html con el cobro y el formulario

    DEFINIR vista de modificar cobro (payment_update), con sesión y permiso
        OBTENER la empresa del usuario y el cobro
        CREAR el formulario con los datos enviados o con los del cobro
        LIMITAR los clientes a los de la empresa
        SI el usuario ha enviado el formulario (POST) y es válido
            ACTUALIZAR el cobro
            CALCULAR el importe del cobro
            REDIRIGIR a la página del cobro
        DEVOLVER la plantilla payment_form.html con el formulario

    DEFINIR vista de borrar cobro (payment_delete), con sesión y permiso
        OBTENER la empresa del usuario y el cobro
        SI el usuario ha confirmado (POST)
            BORRAR el cobro
            ESCRIBIR en el log
            REDIRIGIR a la lista de cobros
        DEVOLVER la plantilla payment_confirm_delete.html

    DEFINIR vista de quitar línea (line_delete), con sesión y permiso
        OBTENER la empresa del usuario, la línea y su cobro
        SI el usuario ha pulsado el botón (POST)
            BORRAR la línea
            CALCULAR el importe del cobro
        REDIRIGIR a la página del cobro
FIN
"""

import logging

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, permission_required
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import Group
from django.shortcuts import get_object_or_404, redirect, render

from web.forms import (
    CompanyForm,
    CustomerForm,
    PaymentForm,
    ProductForm,
    ProductPaymentForm,
)
from web.models import (
    Company,
    Customer,
    Payment,
    Product,
    ProductPayment,
    Profile,
)


def home(request):
    """Muestra la página de inicio."""
    if request.user.is_authenticated:
        if not Profile.objects.filter(user=request.user).exists():
            return redirect("company_create")
    return render(request, "home.html")


def register(request):
    """Registra un usuario nuevo e inicia su sesión."""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            group = Group.objects.get(name="Empresas")
            user.groups.add(group)
            login(request, user)
            logging.info(f"Usuario registrado: {user}")
            return redirect("home")
    else:
        form = UserCreationForm()
    return render(request, "registration/register.html", {"form": form})


@login_required
def company_create(request):
    """Guarda la empresa del usuario y la une a su perfil."""
    if Profile.objects.filter(user=request.user).exists():
        return redirect("home")
    if request.method == "POST":
        form = CompanyForm(request.POST)
        if form.is_valid():
            company = form.save()
            Profile.objects.create(user=request.user, company=company)
            logging.info(f"Empresa {company.pk} creada por {request.user}")
            return redirect("home")
    else:
        form = CompanyForm()
    return render(request, "company/company_form.html", {"form": form})


@login_required
@permission_required("web.view_customer", raise_exception=True)
def customer_list(request):
    """Muestra los clientes de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    customers = Customer.objects.filter(company=company)
    return render(
        request,
        "customer/customer_list.html",
        {"customers": customers},
    )


@login_required
@permission_required("web.add_customer", raise_exception=True)
def customer_create(request):
    """Crea un cliente en la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    if request.method == "POST":
        form = CustomerForm(request.POST)
        if form.is_valid():
            customer = form.save(commit=False)
            customer.company = company
            customer.save()
            logging.info(f"Cliente {customer.pk} creado por {request.user}")
            return redirect("customer_list")
    else:
        form = CustomerForm()
    return render(request, "customer/customer_form.html", {"form": form})


@login_required
@permission_required("web.change_customer", raise_exception=True)
def customer_update(request, pk):
    """Modifica un cliente de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    customer = get_object_or_404(Customer, pk=pk, company=company)
    if request.method == "POST":
        form = CustomerForm(request.POST, instance=customer)
        if form.is_valid():
            form.save()
            return redirect("customer_list")
    else:
        form = CustomerForm(instance=customer)
    return render(request, "customer/customer_form.html", {"form": form})


@login_required
@permission_required("web.delete_customer", raise_exception=True)
def customer_delete(request, pk):
    """Borra un cliente de la empresa del usuario si no tiene cobros."""
    company = get_object_or_404(Company, profiles__user=request.user)
    customer = get_object_or_404(Customer, pk=pk, company=company)
    has_payments = customer.payments.exists()
    if request.method == "POST" and not has_payments:
        customer.delete()
        logging.info(f"Cliente {pk} borrado por {request.user}")
        return redirect("customer_list")
    return render(
        request,
        "customer/customer_confirm_delete.html",
        {"customer": customer, "has_payments": has_payments},
    )


@login_required
@permission_required("web.view_product", raise_exception=True)
def product_list(request):
    """Muestra los productos de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    products = Product.objects.filter(company=company)
    return render(request, "product/product_list.html", {"products": products})


@login_required
@permission_required("web.add_product", raise_exception=True)
def product_create(request):
    """Crea un producto de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    if request.method == "POST":
        form = ProductForm(request.POST)
        if form.is_valid():
            product = form.save(commit=False)
            product.company = company
            product.save()
            logging.info(f"Producto {product.pk} creado por {request.user}")
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "product/product_form.html", {"form": form})


@login_required
@permission_required("web.change_product", raise_exception=True)
def product_update(request, pk):
    """Modifica un producto de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    product = get_object_or_404(Product, pk=pk, company=company)
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
    return render(request, "product/product_form.html", {"form": form})


@login_required
@permission_required("web.delete_product", raise_exception=True)
def product_delete(request, pk):
    """Borra un producto de la empresa del usuario si no tiene cobros."""
    company = get_object_or_404(Company, profiles__user=request.user)
    product = get_object_or_404(Product, pk=pk, company=company)
    has_payments = product.lines.exists()
    if request.method == "POST" and not has_payments:
        product.delete()
        logging.info(f"Producto {pk} borrado por {request.user}")
        return redirect("product_list")
    return render(
        request,
        "product/product_confirm_delete.html",
        {"product": product, "has_payments": has_payments},
    )


@login_required
@permission_required("web.view_payment", raise_exception=True)
def payment_list(request):
    """Muestra los cobros de la empresa del usuario."""
    company = get_object_or_404(Company, profiles__user=request.user)
    payments = Payment.objects.filter(company=company)
    return render(request, "payment/payment_list.html", {"payments": payments})


@login_required
@permission_required("web.add_payment", raise_exception=True)
def payment_create(request):
    """Crea un cobro, todavía sin productos."""
    company = get_object_or_404(Company, profiles__user=request.user)
    if request.method == "POST":
        form = PaymentForm(request.POST)
    else:
        form = PaymentForm(
            initial={"irpf_percentage": company.default_irpf_percentage}
        )
    form.fields["customer"].queryset = Customer.objects.filter(company=company)
    if request.method == "POST" and form.is_valid():
        payment = form.save(commit=False)
        payment.company = company
        payment.save()
        logging.info(f"Cobro {payment.pk} creado por {request.user}")
        return redirect("payment_detail", payment.pk)
    return render(request, "payment/payment_form.html", {"form": form})


@login_required
@permission_required("web.change_payment", raise_exception=True)
def payment_detail(request, pk):
    """Muestra un cobro y le añade productos."""
    company = get_object_or_404(Company, profiles__user=request.user)
    payment = get_object_or_404(Payment, pk=pk, company=company)
    if request.method == "POST":
        form = ProductPaymentForm(request.POST)
    else:
        form = ProductPaymentForm()
    form.fields["product"].queryset = Product.objects.filter(company=company)
    if request.method == "POST" and form.is_valid():
        line = form.save(commit=False)
        line.payment = payment
        line.save()
        payment.update_amount()
        return redirect("payment_detail", payment.pk)
    return render(
        request,
        "payment/payment_detail.html",
        {"payment": payment, "form": form},
    )


@login_required
@permission_required("web.change_payment", raise_exception=True)
def payment_update(request, pk):
    """Modifica los datos de un cobro y recalcula su importe."""
    company = get_object_or_404(Company, profiles__user=request.user)
    payment = get_object_or_404(Payment, pk=pk, company=company)
    if request.method == "POST":
        form = PaymentForm(request.POST, instance=payment)
    else:
        form = PaymentForm(instance=payment)
    form.fields["customer"].queryset = Customer.objects.filter(company=company)
    if request.method == "POST" and form.is_valid():
        payment = form.save()
        payment.update_amount()
        return redirect("payment_detail", payment.pk)
    return render(request, "payment/payment_form.html", {"form": form})


@login_required
@permission_required("web.delete_payment", raise_exception=True)
def payment_delete(request, pk):
    """Borra un cobro de la empresa del usuario con sus líneas."""
    company = get_object_or_404(Company, profiles__user=request.user)
    payment = get_object_or_404(Payment, pk=pk, company=company)
    if request.method == "POST":
        payment.delete()
        logging.info(f"Cobro {pk} borrado por {request.user}")
        return redirect("payment_list")
    return render(
        request,
        "payment/payment_confirm_delete.html",
        {"payment": payment},
    )


@login_required
@permission_required("web.delete_productpayment", raise_exception=True)
def line_delete(request, pk):
    """Quita un producto de un cobro y recalcula su importe."""
    company = get_object_or_404(Company, profiles__user=request.user)
    line = get_object_or_404(ProductPayment, pk=pk, payment__company=company)
    payment = line.payment
    if request.method == "POST":
        line.delete()
        payment.update_amount()
    return redirect("payment_detail", payment.pk)