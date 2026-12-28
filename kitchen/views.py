from django.db.models import Model
from django.shortcuts import render
from django.views import generic

from kitchen.models import Cook, Dish, DishType

def index(request):
    context  = {}
    return render(request,"kitchen/index.html", context=context)

class CookListView(generic.ListView):
    model = Cook
    queryset = Cook.objects.all()
    template_name = "kitchen/cook_list.html"


class DishListView(generic.ListView):
    model = Dish
    queryset = Dish.objects.all()
    template_name = "kitchen/dish_list.html"

class DishTypeListView(generic.ListView):
    model = DishType
    queryset = DishType.objects.all()
    template_name = "kitchen/dish-type_list.html"