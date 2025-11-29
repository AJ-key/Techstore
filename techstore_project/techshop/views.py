from decimal import Decimal

from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Product
from .forms import AddToCartForm


CART_SESSION_KEY = "techshop_cart"


def _get_cart(request):

    cart = request.session.get(CART_SESSION_KEY)
    if cart is None:
        cart = {}
        request.session[CART_SESSION_KEY] = cart
    return cart


def product_list(request):

    products = Product.objects.filter(is_active=True)

    phones = products.filter(category=Product.CATEGORY_PHONE)
    laptops = products.filter(category=Product.CATEGORY_LAPTOP)
    accessories = products.filter(category=Product.CATEGORY_ACCESSORY)

    context = {
        "phones": phones,
        "laptops": laptops,
        "accessories": accessories,
    }
    return render(request, "techshop/product_list.html", context)


def product_detail(request, pk):

    product = get_object_or_404(Product, pk=pk, is_active=True)

    if request.method == "POST":
        form = AddToCartForm(request.POST)
        if form.is_valid():
            quantity = form.cleaned_data["quantity"]
            cart = _get_cart(request)
            pid = str(product.id)
            cart[pid] = cart.get(pid, 0) + quantity
            request.session[CART_SESSION_KEY] = cart
            return redirect("techshop:cart")
    else:
        form = AddToCartForm()

    return render(
        request,
        "techshop/product_detail.html",
        {"product": product, "form": form},
    )


def add_to_cart(request, product_id):

    product = get_object_or_404(Product, id=product_id, is_active=True)

    cart = _get_cart(request)
    pid = str(product.id)
    cart[pid] = cart.get(pid, 0) + 1
    request.session[CART_SESSION_KEY] = cart

    return redirect(reverse("techshop:cart"))


def cart_view(request):

    cart = _get_cart(request)

    items = []
    total = Decimal("0.00")

    if cart:
        products = Product.objects.filter(id__in=cart.keys(), is_active=True)
        for product in products:
            qty = int(cart.get(str(product.id), 0))
            line_total = product.price * qty
            total += line_total
            items.append(
                {
                    "product": product,
                    "quantity": qty,
                    "line_total": line_total,
                }
            )

    context = {
        "items": items,
        "total": total,
    }
    return render(request, "techshop/cart.html", context)


def remove_from_cart(request, product_id):

    cart = _get_cart(request)
    pid = str(product_id)
    if pid in cart:
        del cart[pid]
        request.session[CART_SESSION_KEY] = cart
    return redirect("techshop:cart")


def clear_cart(request):

    request.session[CART_SESSION_KEY] = {}
    return redirect("techshop:cart")
