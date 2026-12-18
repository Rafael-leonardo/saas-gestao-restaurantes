from django.urls import path
from . import views

urlpatterns = [
    path("", views.restaurant_list, name="restaurant_list"),
    path("novo/", views.restaurant_create, name="restaurant_create"),
    path("selecionar/", views.select_restaurant, name="select_restaurant"),
    path("<int:restaurant_id>", views.restaurant_detail, name="restaurant_detail"),
]  