from django.db.models import Q
from django.shortcuts import render

from .models import Publication, TeamMember


def index(request):
    members_count = TeamMember.objects.filter(is_active=True).count()
    publications_count = Publication.objects.count()
    latest = Publication.objects.select_related("author")[:3]
    return render(request, "app3_portfolio/index.html", {
        "members_count": members_count,
        "publications_count": publications_count,
        "latest": latest,
    })


def members(request):
    queryset = TeamMember.objects.all()

    specialty = request.GET.get("specialty", "").strip()
    active = request.GET.get("active")
    search = request.GET.get("q", "").strip()

    if specialty:
        queryset = queryset.filter(specialty__icontains=specialty)
    if active == "1":
        queryset = queryset.filter(is_active=True)
    elif active == "0":
        queryset = queryset.filter(is_active=False)
    if search:
        queryset = queryset.filter(
            Q(full_name__icontains=search) | Q(email__icontains=search)
        )

    sort = request.GET.get("sort", "full_name")
    allowed = {"full_name", "-full_name", "email", "-email", "specialty", "-specialty"}
    if sort not in allowed:
        sort = "full_name"
    queryset = queryset.order_by(sort)

    specialties = (
        TeamMember.objects.exclude(specialty="")
        .values_list("specialty", flat=True)
        .distinct()
    )

    return render(request, "app3_portfolio/members.html", {
        "members": queryset,
        "sort": sort,
        "specialty": specialty,
        "active": active or "",
        "search": search,
        "specialties": sorted(set(specialties)),
    })


def publications(request):
    queryset = Publication.objects.select_related("author")

    category = request.GET.get("category", "").strip()
    search = request.GET.get("q", "").strip()

    if category:
        queryset = queryset.filter(category__icontains=category)
    if search:
        queryset = queryset.filter(
            Q(title__icontains=search)
            | Q(summary__icontains=search)
            | Q(body__icontains=search)
        )

    sort = request.GET.get("sort", "-published_at")
    allowed = {
        "title", "-title",
        "published_at", "-published_at",
        "views_count", "-views_count",
        "category", "-category",
    }
    if sort not in allowed:
        sort = "-published_at"
    queryset = queryset.order_by(sort)

    categories = (
        Publication.objects.exclude(category="")
        .values_list("category", flat=True)
        .distinct()
    )

    return render(request, "app3_portfolio/publications.html", {
        "publications": queryset,
        "sort": sort,
        "category": category,
        "search": search,
        "categories": sorted(set(categories)),
    })
