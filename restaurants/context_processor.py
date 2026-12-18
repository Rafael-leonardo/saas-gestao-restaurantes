from .models import RestaurantMember
from .services import get_selected_restaurant


def restaurant_context(request):

    if not request.user.is_authenticated:
        return {
            "user_restaurants": [],
            "selected_restaurant": None,
        }

    memberships = RestaurantMember.objects.filter(
        user=request.user,
        active=True,
        restaurant__active=True
    ).select_related("restaurant")

    selected_restaurant = get_selected_restaurant(request)

    return {
        "user_restaurants": memberships,
        "selected_restaurant": selected_restaurant,
    }