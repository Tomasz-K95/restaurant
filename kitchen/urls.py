from django.urls import path, include
from kitchen.views import index
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", index, name="index"),
    path("accounts/", include("django.contrib.auth.urls")),
    ] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)


app_name = "restaurant"