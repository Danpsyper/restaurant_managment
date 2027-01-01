from django.urls import path

from restaurant import views

app_name = "restaurant"

urlpatterns = [
    path("", views.index, name="index"),
    path("dishes/", views.DishListView.as_view(), name="dish-list"),
    path("dishes/<int:pk>/", views.DishDetailView.as_view(), name="dish-detail"),
    path("dish-types/", views.DishTypeListView.as_view(), name="dish-type-list"),
    path("dish-types/<int:pk>/", views.DishTypeDetailView.as_view(), name="dish-type-detail"),
    path("ingredients/", views.IngredientListView.as_view(), name="ingredient-list"),
    path("ingredients/<int:pk>/", views.IngredientDetailView.as_view(), name="ingredient-detail"),
    path("cooks/", views.CookListView.as_view(), name="cook-list"),
    path("cooks/<int:pk>/", views.CookDetailView.as_view(), name="cook-detail"),

]
