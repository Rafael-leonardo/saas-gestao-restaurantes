from django import forms
from .models import Restaurant


class RestaurantForm(forms.ModelForm):

    class Meta:
        model = Restaurant

        fields = [
            "name",
            "cnpj",
            "email",
            "phone",
            "address",
        ]

        widgets = {
            "name": forms.TextInput(attrs={
                "placeholder": "Nome do restaurante"
            }),

            "cnpj": forms.TextInput(attrs={
                "placeholder": "00.000.000/0000-00"
            }),

            "email": forms.EmailInput(attrs={
                "placeholder": "contato@restaurante.com"
            }),

            "phone": forms.TextInput(attrs={
                "placeholder": "(00) 00000-0000"
            }),

            "address": forms.Textarea(attrs={
                "placeholder": "Endereço completo",
                "rows": 3
            }),
        }