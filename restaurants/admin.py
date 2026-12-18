from django.contrib import admin
from .models import Restaurant, RestaurantMember

@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ["name", 
        "cnpj", 
        "email", 
        "active", 
        "created_at"
    ]
    search_fields = ["name", "cnpj", "email"]
    list_filter = ["active"]

@admin.register(RestaurantMember)
class RestaurantMemberAdmin(admin.ModelAdmin):
    list_display = ["user", "restaurant", "role", "active"]
    list_filter = [ 
        "role", 
        "active"
    ]
    search_fields = ["user__username", "restaurant__name"] 