from django.urls import path

from . import views

app_name = "app3"

urlpatterns = [
    path("", views.index, name="index"),
    path("members/", views.members, name="members"),
    path("publications/", views.publications, name="publications"),
]
