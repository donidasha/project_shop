from django.urls import path

from . import views

urlpatterns = [
    path("items/", views.item_list, name="item_list"),
    path("item/<int:item_id>", views.item_detail, name="item_detail"),
    path("", views.home, name="home"),
    path("cart/", views.shopping_cart, name="shopping_cart"),
    path("register/", views.register, name="register"),
    path("cart/add/<int:item_id>", views.add_to_cart, name="add_to_cart")
]
