from django.views.decorators.http import require_POST
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from restaurants.services import get_selected_restaurant
from .forms import ProductForm
from .models import Product

@login_required
def product_list(request):
    restaurant = get_selected_restaurant(request)
    if not restaurant:
        messages.warning(
        request,
        "Selecione um restaurante para visualizar os produtos."
        )
        return redirect("restaurant_list")
    
    products = Product.objects.filter(
        restaurant=restaurant,
        deleted=False
    )

    active_count = products.filter(active=True).count()

    return render(
        request,
        "products/list.html",
        {
            "products": products,
            "restaurant": restaurant,
            "active_count": active_count,
        }
    )

@login_required
def product_create(request):
    restaurant = get_selected_restaurant(request)

    if not restaurant:
        messages.warning(
            request,
            "Selecone um restaurante antes de cadastrar um produto"
        )
        return redirect("restaurant_list")
    
    if request.method == "POST":

        form = ProductForm(request.POST)

        if form.is_valid():
            product = form.save(commit=False)
            product.restaurant = restaurant
            product.save()
            messages.success(
                request,
                "Produto cadastrado com sucesso"
            )
            return redirect("product_list")
    
    else:
        form = ProductForm()
    
    return render(
        request,
        "products/create.html",
        {
            "form": form,
            "restaurant": restaurant
        }
    )

@login_required
def product_toggle(request, product_id):
    restaurant = get_selected_restaurant(request)

    if not restaurant:
        return redirect("restaurant_list")

    product = get_object_or_404(
        Product,
        id=product_id,
        restaurant=restaurant
    )

    if request.method == "POST":
        product.active = not product.active
        product.save(update_fields=["active", "updated_at"])

        messages.success(
            request,
            "Status do produto atualizado"
        )

    return redirect("product_list")


@login_required
def product_edit(request, product_id):
    restaurant = get_selected_restaurant(request)
    if not restaurant:
        messages.warning(
            request,
            "Selecione um restaurante antes de editar produtos."
        )
        return redirect("restaurant_list")
    product = get_object_or_404(
        Product,
        id=product_id,
        restaurant=restaurant
    )
    if request.method == "POST":
        form = ProductForm(request.POST, instance=product)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                "Produto atualizado com sucesso!"
            )
            return redirect("product_list")
    else:
        form = ProductForm(instance=product)
    return render(
        request,
        "products/edit.html",
        {
            "form": form,
            "restaurant": restaurant,
            "product": product,
        }
    )

@login_required
@require_POST
def product_delete(request, product_id):
    restaurant = get_selected_restaurant(request)
    if not restaurant:
        return redirect("restaurant_list")
    product = get_object_or_404(
        Product,
        id=product_id,
        restaurant=restaurant
    )
    product.deleted = True
    product.save(update_fields=["deleted"])
    messages.success(
        request,
        "Produto removido com sucesso."
    )
    return redirect("product_list")