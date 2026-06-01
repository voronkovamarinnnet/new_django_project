from django.urls import path

from . import views

app_name = "app2"

urlpatterns = [
    path("", views.index, name="index"),
    path("page/<slug:slug>/", views.page, name="page"),
    path("persons/", views.persons, name="persons"),
]
