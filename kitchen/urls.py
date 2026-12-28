from django.urls import path, include
from kitchen.views import index, CookListView, DishListView, DishTypeListView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", index, name="index"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("cook/list/",CookListView.as_view(), name="cook-list"),
    path("dish/list/", DishListView.as_view(), name="dish-list"),
    path("dish/type/", DishTypeListView.as_view(), name="dish_type-list"),
    ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


app_name = "restaurant"