from django.urls import path
from . import views

urlpatterns = [

    path(
        "bandit/<int:pk>/",
        views.bandit_scan,
        name="bandit_scan"
    ),

]