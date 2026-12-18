from .models import Restaurant

def get_selected_restaurant(request):
    if not request.user.is_authenticated:
        return None
    restaurant_id = request.session.get("restaurant_id")

    if not restaurant_id:
        return None
    
    restaurant = Restaurant.objects.filter(
        id=restaurant_id,
        active=True,
        members__user=request.user,
        members__active=True
    ).first()

    if restaurant is None:
        request.session.pop("restaurant_id", None)

    return restaurant