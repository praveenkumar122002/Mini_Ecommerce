from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required, user_passes_test
from orders.models import Order
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User
from django.contrib import messages
from catalog.models import Product
from orders.pdf import render_order_pdf


def home(request):
    return render(request, "frontend/home.html")

def product_detail(request, pid):
    return render(request, "frontend/product_detail.html", {"pid": pid})


def cart_page(request):
    return render(request, "frontend/cart.html")


def checkout_page(request):
    return render(request, "frontend/checkout.html")


def order_success(request, oid):
    return render(request, "frontend/order_success.html", {"oid": oid})


@login_required
def order_receipt_page(request, oid):
    order = get_object_or_404(Order, id=oid, user=request.user)
    return render(request, "orders/receipt.html", {"order": order})

def login_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            # Redirect admin to dashboard
            if user.is_staff:
                return redirect("admin_dashboard")
            return redirect("home")
        else:
            return render(request, "frontend/login.html", {"error": "Invalid credentials"})
    return render(request, "frontend/login.html")

def signup_page(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        if User.objects.filter(username=username).exists():
            return render(request, "frontend/signup.html", {"error": "Username already taken"})
        user = User.objects.create_user(username=username, password=password)
        user.save()
        login(request, user)
        # Redirect admin user after signup if needed
        if user.is_staff:
            return redirect("admin_dashboard")
        return redirect("home")
    return render(request, "frontend/signup.html")

@user_passes_test(lambda u: u.is_staff)
def admin_dashboard(request):
    return render(request, "frontend/admin_dashboard.html")

@user_passes_test(lambda u: u.is_staff)
def edit_product_page(request, pid):
    product = get_object_or_404(Product, id=pid)

    if request.method == "POST":
        # Update product via API using JSON body
        product.name = request.POST.get("name", product.name)
        product.description = request.POST.get("description", product.description)
        product.price = request.POST.get("price", product.price)
        product.stock = request.POST.get("stock", product.stock)
        product.save()
        return redirect("admin_dashboard")

    return render(request, "frontend/edit_product.html", {"product": product})
@login_required
def download_receipt(request, oid):
    if request.user.is_staff:
        order = get_object_or_404(Order, id=oid)
    else:
        order = get_object_or_404(Order, id=oid, user=request.user)
    return render_order_pdf(order)
