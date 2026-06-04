from django.urls import path
from . import views

app_name = "app2"

urlpatterns = [
    path("", views.index, name="index"),           # ← главная страница (список страниц)
    path("exchange/", views.exchange_catalog, name="exchange"),
    path("page/<slug:slug>/", views.page, name="page"),
    path("persons/", views.persons, name="persons"),  # ← старая таблица участников
]