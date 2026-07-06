from django.urls import path
from . import views

urlpatterns = [

    path("", views.repository_list, name="repository_list"),

    path("add/", views.add_repository, name="add_repository"),

    path(
        "clone/<int:pk>/",
        views.clone_repository,
        name="clone_repository"
    ),
]