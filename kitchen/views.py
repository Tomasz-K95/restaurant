from django.contrib.auth import get_user_model, logout
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views import generic
from kitchen.forms import DishForm, DishTypeForm, CookSearchForm
from kitchen.models import (Cook,
                            Dish,
                            DishType)


@login_required()
def index(request):
    context  = {}
    return render(request,"kitchen/index.html", context=context)


class CookListView(LoginRequiredMixin,generic.ListView):
    model = Cook
    queryset = Cook.objects.all()
    template_name = "kitchen/cook_list.html"
    paginate_by = 5

    def get_context_data(
        self, *, object_list = ..., **kwargs):
        context =super(CookListView, self).get_context_data(**kwargs)
        user = self.request.GET.get("username", "")
        context["search_form"] = CookSearchForm(
            initial={"username":user}
        )
        return context

    def get_queryset(self):
        form = CookSearchForm(self.request.GET)
        if form.is_valid():
            return self.queryset.filter(username__icontains=form.cleaned_data["username"])
        return self.queryset


@login_required()
def cook_detail_view(request: HttpRequest, pk:int) -> HttpResponse:
    cook =Cook.objects.get(id=pk)
    context = {
        "cook": cook,
    }
    return render(request, "kitchen/cook_detail.html", context=context)


class CookCreateView(LoginRequiredMixin,generic.CreateView):
    model = get_user_model()
    fields = ("username", "password", "first_name", "last_name", "email", "years_of_experience", "specialty",)
    success_url = reverse_lazy("restaurant:cook-list")


class CookUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Cook
    fields = ("username", "password", "first_name", "last_name", "email", "years_of_experience", "specialty",)
    success_url = reverse_lazy("restaurant:cook-list")
    template_name = "kitchen/cook_form.html"


class CookDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = get_user_model()
    success_url = reverse_lazy("restaurant:cook-list")


class DishListView(LoginRequiredMixin, generic.ListView):
    model = Dish
    queryset = Dish.objects.all()
    template_name = "kitchen/dish_list.html"
    paginate_by = 10


@login_required()
def dish_detail_view(request: HttpRequest, pk: int) -> HttpResponse:
    dish = Dish.objects.get(id=pk)
    context  = {
        "dish": dish
    }
    return render(request, "kitchen/dsih_detail.html", context=context)


class DishDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = Dish
    success_url = reverse_lazy("restaurant:dish-list")


class DishCreateView(LoginRequiredMixin, generic.CreateView):
    model = Dish
    form_class = DishForm
    success_url = reverse_lazy("restaurant:dish-list")


class DishUpdateView(LoginRequiredMixin, generic.UpdateView):
    model = Dish
    form_class = DishForm
    success_url = reverse_lazy("restaurant:dish-list")


class DishTypeListView(LoginRequiredMixin, generic.ListView):
    model = DishType
    queryset = DishType.objects.all()
    template_name = "kitchen/dish-type_list.html"
    paginate_by = 10


class DishTypeCreateView(LoginRequiredMixin, generic.CreateView):
    model = DishType
    form_class = DishTypeForm
    success_url = reverse_lazy("restaurant:dish_type-list")


class DishTypeDeleteView(LoginRequiredMixin, generic.DeleteView):
    model = DishType
    success_url = reverse_lazy("restaurant:dish_type-list")