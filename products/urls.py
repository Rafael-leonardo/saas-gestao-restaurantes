from django.urls import path
from . import views

urlpatterns = [
    path("", views.product_list, name="product_list"),
    path("novo/", views.product_create, name="product_create"),
    path("<int:product_id>/alternar-status", views.product_toggle, name="product_toggle"),
    path("<int:product_id>/editar/", views.product_edit, name="product_edit"),
    path("<int:product_id>/excluir/", views.product_delete, name="product_delete"),
]