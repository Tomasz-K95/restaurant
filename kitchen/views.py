from django.contrib.auth import get_user_model
from django.http import HttpRequest, HttpResponse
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


def cook_detail_view(request: HttpRequest, pk:int) -> HttpResponse:
    cook =Cook.objects.get(id=pk)
    context = {
        "cook": cook,
    }
    return render(request, "kitchen/cook_detail.html", context=context)


class CookCreateView(generic.CreateView):
    model = get_user_model()
    fields = ("username", "password", "first_name", "last_name", "email", "years_of_experience", "specialty",)
    success_url = reverse_lazy("restaurant:cook-list")


class CookUpdateView(generic.UpdateView):
    model = Cook
    fields = ("username", "password", "first_name", "last_name", "email", "years_of_experience", "specialty",)
    success_url = reverse_lazy("restaurant:cook-list")
    template_name = "kitchen/cook_form.html"


class CookDeleteView(generic.DeleteView):
    model = get_user_model()
    success_url = reverse_lazy("restaurant:cook-list")


class DishListView(generic.ListView):
    model = Dish
    queryset = Dish.objects.all()
    template_name = "kitchen/dish_list.html"


def dish_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    dish = Dish.objects.get(id=pk)
    context  = {
        "dish": dish
    }
    return render(request, "kitchen/dsih_detail.html", context=context)


class DishDeleteView(generic.DeleteView):
    model = Dish
    success_url = reverse_lazy("restaurant:dish-list")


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