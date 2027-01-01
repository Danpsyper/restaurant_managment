from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.views import generic

from .models import Cook, Dish, DishType, Ingredient


@login_required
def index(request):
    num_cooks = Cook.objects.count()
    num_dishes = Dish.objects.count()
    num_dish_types = DishType.objects.count()
    num_ingredients = Ingredient.objects.count()

    num_visits = request.session.get("num_visits", 0)
    request.session["num_visits"] = num_visits + 1

    context = {
        "num_cooks": num_cooks,
        "num_dishes": num_dishes,
        "num_dish_types": num_dish_types,
        "num_ingredients": num_ingredients,
        "num_visits": num_visits + 1,
    }

    return render(request, "restaurant/index.html", context=context)


class DishListView(generic.ListView):
    model = Dish
    queryset = Dish.objects.select_related("dish_type")
    paginate_by = 5


class DishDetailView(generic.DetailView):
    model = Dish
    queryset = Dish.objects.select_related("dish_type")


class DishTypeListView(generic.ListView):
    model = DishType
    paginate_by = 5

class DishTypeDetailView(generic.DetailView):
    model = DishType
    queryset = DishType.objects.prefetch_related("dishes")


class IngredientListView(generic.ListView):
    model = Ingredient
    paginate_by = 5

class IngredientDetailView(generic.DetailView):
    model = Ingredient
    queryset = Ingredient.objects.prefetch_related("dishes")


class CookListView(generic.ListView):
    model = Cook
    paginate_by = 5


class CookDetailView(generic.DetailView):
    model = Cook
    queryset = Cook.objects.prefetch_related("dishes__dish_type")
