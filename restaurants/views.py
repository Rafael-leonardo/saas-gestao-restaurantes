from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_POST

from .forms import RestaurantForm
from .models import Restaurant, RestaurantMember

@login_required
def restaurant_list(request):
    memberships = RestaurantMember.objects.filter(
        user=request.user,
        active=True,
        restaurant__active=True
    ).select_related("restaurant")

    return render(
        request,
        "restaurants/list.html",
        {"memberships": memberships}
    )

@login_required
def restaurant_create(request):
    if request.method == "POST":
        form = RestaurantForm(request.POST)

        if form.is_valid():
            with transaction.atomic():
                restaurant = form.save()

                RestaurantMember.objects.create(
                    restaurant=restaurant,
                    user=request.user,
                    role=RestaurantMember.Role.OWNER
                )
            messages.success(
                request,
                "Restaurante cadastrado"
            )
            return redirect("restaurant_list")
    else:
        form = RestaurantForm()
    
    return render(
        request,
        "restaurants/create.html",
        {"form": form}
    )

@login_required
def restaurant_detail(request, restaurant_id):

    membership = get_object_or_404(
        RestaurantMember.objects.select_related("restaurant"),
        restaurant_id=restaurant_id,
        user=request.user,
        active=True,
        restaurant__active=True
    )

    return render(
        request,
        "restaurants/detail.html",
        {
            "restaurant": membership.restaurant,
            "membership": membership
        }
    )
    
@login_required
@require_POST
def select_restaurant(request):
    restaurant_id = request.POST.get("restaurant_id")
    membership = get_object_or_404(
        RestaurantMember.objects.select_related("restaurant"),
        restaurant_id=restaurant_id,
        user=request.user,
        active=True,
        restaurant__active=True
    )
    request.session["restaurant_id"] = membership.restaurant.id

    messages.success(
        request,
        f"Restaurante selecionado: {membership.restaurant.name}"
    )
    return redirect("dashboard")