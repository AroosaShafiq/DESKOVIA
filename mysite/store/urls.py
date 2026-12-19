
from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("products/", views.products_page, name="products"),
    path("about/", views.about, name="about"),
    path("cart/", views.cart, name="cart"),
    path("checkout/", views.checkout, name="checkout"),
    path(
        "product/<int:product_id>/",
        views.product_detail,
        name="product_detail"
    ),
]
