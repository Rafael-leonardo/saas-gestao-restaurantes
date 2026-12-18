from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = [
        "name",
        "restaurant",
        "category",
        "price",
        "active",
    ]

    search_fields = [
        "name",
        "category",
        "restaurant__name",
    ]

    list_filter = [
        "active",
        "category",
        "restaurant",
    ]

    ordering = ["name"]