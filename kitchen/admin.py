from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Cook, Dish, DishType


# Register your models here.
@admin.register(Cook)
class CookAdmin(UserAdmin):
    list_display = UserAdmin.list_display + ("years_of_experience",)
    fieldsets =  UserAdmin.fieldsets + (
    (("Additional info",{"fields": ("years_of_experience",)}),
     ))

admin.site.register(Dish)
admin.site.register(DishType)