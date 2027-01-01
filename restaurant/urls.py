from django.urls import path

from . import views

app_name = "restaurant"

urlpatterns = [
    path("", views.index, name="index"),
    path("dishes/", views.DishListView.as_view(), name="dish-list"),
    path("dish-types/", views.DishTypeListView.as_view(), name="dish-type-list"),
    path("ingredients/", views.IngredientListView.as_view(), name="ingredient-list"),
    path("cooks/", views.CookListView.as_view(), name="cook-list"),
]

app_name = "restaurant"
