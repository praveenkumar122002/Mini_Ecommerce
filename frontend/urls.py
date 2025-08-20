from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("product/<int:pid>/", views.product_detail, name="product_detail_page"),
    path("dashboard/products/<int:pid>/edit/", views.edit_product_page, name="edit_product_page"),
    path("cart/", views.cart_page, name="cart_page"),
    path("checkout/", views.checkout_page, name="checkout_page"),
    path("orders/success/<int:oid>/", views.order_success, name="order_success"),
    path("login/", views.login_page, name="login_page"),
    path("signup/", views.signup_page, name="signup_page"),
    path("orders/receipt/<int:oid>/", views.download_receipt, name="download_receipt"),
    path("dashboard/", views.admin_dashboard, name="admin_dashboard"),  # custom admin UI
]
