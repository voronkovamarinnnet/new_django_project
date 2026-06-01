from django.contrib import messages
from django.db.models import Avg, Count, Max, Min
from django.shortcuts import redirect, render
from django.urls import reverse

from .forms import ProgramReviewForm
from .models import AboutMe, Classmate, EducationalProgram, ProgramReview, Supervisor


def index(request):
    program = EducationalProgram.objects.first()
    return render(request, "app1_program/index.html", {"program": program})


def program_info(request):
    program = EducationalProgram.objects.first()
    return render(request, "app1_program/program.html", {"program": program})


def about_me(request):
    people = AboutMe.objects.all()
    return render(request, "app1_program/person_table.html", {
        "title": "Обо мне",
        "people": people,
        "show_bio": True,
    })


def supervisors(request):
    people = Supervisor.objects.all()
    return render(request, "app1_program/person_table.html", {
        "title": "Руководство программы",
        "people": people,
        "show_position": True,
    })


def classmates(request):
    people = Classmate.objects.all()
    return render(request, "app1_program/person_table.html", {
        "title": "Сокурсники",
        "people": people,
        "show_group": True,
    })


def reviews(request):
    from django.db import models as db_models

    queryset = ProgramReview.objects.all()
    min_rating = request.GET.get("min_rating")
    max_rating = request.GET.get("max_rating")
    search = request.GET.get("q", "").strip()

    if min_rating:
        queryset = queryset.filter(rating__gte=min_rating)
    if max_rating:
        queryset = queryset.filter(rating__lte=max_rating)
    if search:
        queryset = queryset.filter(
            db_models.Q(author_nickname__icontains=search)
            | db_models.Q(content__icontains=search)
        )

    sort = request.GET.get("sort", "-created_at")
    allowed = {
        "created_at", "-created_at",
        "rating", "-rating",
        "author_nickname", "-author_nickname",
    }
    if sort in allowed:
        queryset = queryset.order_by(sort)
    else:
        queryset = queryset.order_by("-created_at")

    return render(request, "app1_program/reviews.html", {
        "reviews": queryset,
        "sort": sort,
        "min_rating": min_rating or "",
        "max_rating": max_rating or "",
        "search": search,
    })


def review_add(request):
    if request.method == "POST":
        form = ProgramReviewForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Отзыв сохранён в базе данных.")
            return redirect(reverse("app1:reviews"))
    else:
        form = ProgramReviewForm()
    return render(request, "app1_program/review_form.html", {"form": form})


def review_stats(request):
    stats = ProgramReview.objects.aggregate(
        total=Count("id"),
        avg_rating=Avg("rating"),
        min_rating=Min("rating"),
        max_rating=Max("rating"),
    )
    by_rating = (
        ProgramReview.objects.values("rating")
        .annotate(count=Count("id"))
        .order_by("rating")
    )
    return render(request, "app1_program/review_stats.html", {
        "stats": stats,
        "by_rating": by_rating,
    })
