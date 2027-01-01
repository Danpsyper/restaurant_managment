from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Cook, Dish, DishType, Ingredient


@admin.register(Cook)
class CookAdmin(UserAdmin):
    list_display = UserAdmin.list_display + ("years_of_experience",)
    fieldsets = UserAdmin.fieldsets + (
        ("Experience", {"fields": ("years_of_experience",)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Experience", {"fields": ("years_of_experience",)}),
    )


admin.site.register(DishType)
admin.site.register(Dish)
admin.site.register(Ingredient)