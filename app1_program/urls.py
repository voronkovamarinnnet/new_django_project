from django.urls import path

from . import views

app_name = "app1"

urlpatterns = [
    path("", views.index, name="index"),
    path("program/", views.program_info, name="program"),
    path("about-me/", views.about_me, name="about_me"),
    path("supervisors/", views.supervisors, name="supervisors"),
    path("classmates/", views.classmates, name="classmates"),
    path("reviews/", views.reviews, name="reviews"),
    path("reviews/add/", views.review_add, name="review_add"),
    path("reviews/stats/", views.review_stats, name="review_stats"),
]
