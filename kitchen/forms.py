from django import forms
from django.forms.widgets import Select

from kitchen.models import Dish, DishType


class DishForm(forms.ModelForm):
    dish_type = forms.ModelChoiceField(
        queryset=DishType.objects.all(),
        widget=Select)

    class Meta:
        model = Dish
        fields = "__all__"

class DishTypeForm(forms.ModelForm):
    class Meta:
        model = DishType
        fields = ("name",)


class CookSearchForm(forms.Form):
    username = forms.CharField(
        max_length=250,
        required=False,
        label="",
        widget=forms.TextInput(attrs={"placeholder":"Search"}))