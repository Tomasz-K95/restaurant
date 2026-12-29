from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from kitchen.views import (index,
                           CookListView,
                           CookCreateView,
                           cook_detail_view,
                           DishListView,
                           dish_detail_view,
                           DishCreateView,
                           DishTypeListView,
                           DishTypeCreateView,
                           )

urlpatterns = [
    path("", index, name="index"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("dish/list/", DishListView.as_view(), name="dish-list"),
    path("dish/create/", DishCreateView.as_view(), name="dish-create"),
    path("dish/<int:pk>/", dish_detail_view, name="dish-detail" ),
    path("dish/type/", DishTypeListView.as_view(), name="dish_type-list"),
    path("dish/type/create/", DishTypeCreateView.as_view(),name="dish_type-create"),
    path("cook/create/", CookCreateView.as_view(), name="cook-create"),
    path("cook/list/", CookListView.as_view(), name="cook-list"),
    path("cook/<int:pk>/", cook_detail_view, name="cook-detail")
    # path("cook/<int:pk>/update", CookUpdateView.as_view(), name="cook-update"),
    ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


app_name = "restaurant"
