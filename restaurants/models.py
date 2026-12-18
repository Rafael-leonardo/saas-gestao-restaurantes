from django.db import models
from django.conf import settings

class Restaurant(models.Model):
    name = models.CharField(max_length=150)
    cnpj = models.CharField(max_length=18, blank=True)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class RestaurantMember(models.Model):

    class Role(models.TextChoices):
        OWNER = "owner" , "Proprietario"
        MANAGER = "manager" , "Gerente"
        EMPLOYEE = "employee" , "Funcionario"

    restaurant = models.ForeignKey(
        Restaurant,
        on_delete= models.CASCADE,
        related_name = "members"
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL, 
        on_delete=models.CASCADE, 
        related_name="restaurant_memberships"
    )

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.EMPLOYEE
    )

    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ("restaurant", "user")
    
    def __str__(self):
        return f"{self.user} - {self.restaurant} ({self.role})"