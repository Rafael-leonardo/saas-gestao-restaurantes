
from django import forms
from .models import Product


class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = [
            "name",
            "description",
            "category",
            "price",
            "active",
        ]
        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Nome do produto"
            }),
            "description": forms.Textarea(attrs={
                "placeholder": "Descrição do produto",
                "rows": 3
            }),
            "category": forms.TextInput(attrs={
                "placeholder": "Ex: Pratos Principais, Aperitivos, Bebidas, Sobremesas"
            }),
            "price": forms.NumberInput(attrs={
                "placeholder": "0,00",
                "step": "0.01",
                "min": "0"
            }),
        }
