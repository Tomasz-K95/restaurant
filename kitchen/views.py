from django.contrib.auth import get_user_model
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from kitchen.forms import DishForm, DishTypeForm
from kitchen.models import (Cook,
                            Dish,
                            DishType)

def index(request):
    context  = {}
    return render(request,"kitchen/index.html", context=context)

class CookListView(generic.ListView):
    model = Cook
    queryset = Cook.objects.all()
    template_name = "kitchen/cook_list.html"

class CookCreateView(generic.CreateView):
    model = get_user_model()
    fields = ("username", "password", "first_name", "last_name", "email", "years_of_experience")
    success_url = reverse_lazy("restaurant:cook-list")


class DishListView(generic.ListView):
    model = Dish
    queryset = Dish.objects.all()
    template_name = "kitchen/dish_list.html"


class DishCreateView(generic.CreateView):
    model = Dish
    form_class = DishForm
    success_url = reverse_lazy("restaurant:dish-list")

class DishTypeListView(generic.ListView):
    model = DishType
    queryset = DishType.objects.all()
    template_name = "kitchen/dish-type_list.html"


class DishTypeCreateView(generic.CreateView):
    model = DishType
    form_class = DishTypeForm
    success_url = reverse_lazy("restaurant:dish_type-list")