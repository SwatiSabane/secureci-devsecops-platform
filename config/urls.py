from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path("admin/", admin.site.urls),

    path("", include("dashboard.urls")),

    path("", include("users.urls")),

    path("repositories/", include("repositories.urls")),

    path("scans/", include("scans.urls")),

    path("", include("django.contrib.auth.urls")),

]