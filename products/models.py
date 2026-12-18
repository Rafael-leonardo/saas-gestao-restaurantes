from django.db import models

class Product(models.Model):
    restaurant = models.ForeignKey(
        "restaurants.Restaurant",
        on_delete=models.CASCADE,
        related_name="products",
    )

    name = models.CharField(max_length=150, verbose_name="Nome do Produto")
    description = models.TextField(blank=True, verbose_name="Descricao")
    category = models.CharField(max_length=100, blank=True, verbose_name="Categoria")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Preco")
    active = models.BooleanField(default=True)
    create_ate = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    deleted = models.BooleanField(default=False, verbose_name="Removido")

    class Meta:
        ordering = ["name"]
        verbose_name = "Produto"
        verbose_name_plural = "Produtos"

    def __str__(self):
        return self.name