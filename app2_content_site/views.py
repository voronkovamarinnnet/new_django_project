from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import SitePage, SitePerson


def index(request):
    pages = SitePage.objects.filter(is_published=True)
    return render(request, "app2_content_site/index.html", {"pages": pages})


def page(request, slug):
    page_obj = get_object_or_404(SitePage, slug=slug, is_published=True)
    pages = SitePage.objects.filter(is_published=True)
    return render(request, "app2_content_site/page.html", {
        "page": page_obj,
        "pages": pages,
    })


def persons(request):
    queryset = SitePerson.objects.all()

    role = request.GET.get("role", "").strip()
    city = request.GET.get("city", "").strip()
    search = request.GET.get("q", "").strip()

    if role:
        queryset = queryset.filter(role__icontains=role)
    if city:
        queryset = queryset.filter(city__icontains=city)
    if search:
        queryset = queryset.filter(
            Q(full_name__icontains=search) | Q(email__icontains=search)
        )

    sort = request.GET.get("sort", "full_name")
    allowed = {"full_name", "-full_name", "email", "-email", "role", "-role", "city", "-city"}
    if sort not in allowed:
        sort = "full_name"
    queryset = queryset.order_by(sort)

    roles = SitePerson.objects.exclude(role="").values_list("role", flat=True).distinct()
    cities = SitePerson.objects.exclude(city="").values_list("city", flat=True).distinct()

    return render(request, "app2_content_site/persons.html", {
        "people": queryset,
        "sort": sort,
        "role": role,
        "city": city,
        "search": search,
        "roles": sorted(set(roles)),
        "cities": sorted(set(cities)),
    })
