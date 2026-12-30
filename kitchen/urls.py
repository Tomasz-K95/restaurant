from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from kitchen.views import (index,
                           CookListView,
                           CookCreateView,
                           CookUpdateView,
                           CookDeleteView,
                           cook_detail_view,
                           DishListView,
                           dish_detail_view,
                           DishCreateView,
                           DishUpdateView,
                           DishDeleteView,
                           DishTypeListView,
                           DishTypeCreateView,
                           DishTypeDeleteView,
                           )

urlpatterns = [
    path("", index, name="index"),
    path("dish/list/", DishListView.as_view(), name="dish-list"),
    path("dish/create/", DishCreateView.as_view(), name="dish-create"),
    path("dish/<int:pk>/", dish_detail_view, name="dish-detail" ),
    path("dish/<int:pk>/delete/", DishDeleteView.as_view(), name="dish-delete"),
    path("dish/<int:pk>/update/", DishUpdateView.as_view(), name="dish-update"),
    path("dish/type/", DishTypeListView.as_view(), name="dish_type-list"),
    path("dish/type/create/", DishTypeCreateView.as_view(),name="dish_type-create"),
    path("dish/type/<int:pk>/delete/", DishTypeDeleteView.as_view(), name="dish_type-delete"),
    path("cook/create/", CookCreateView.as_view(), name="cook-create"),
    path("cook/list/", CookListView.as_view(), name="cook-list"),
    path("cook/<int:pk>/", cook_detail_view, name="cook-detail"),
    path("cook/<int:pk>/update/", CookUpdateView.as_view(), name="cook-update"),
    path("cook/<int:pk>/delete/", CookDeleteView.as_view(), name="cook-delete")
    ]


app_name = "restaurant"
