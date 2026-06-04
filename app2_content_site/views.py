from django.db.models import Q
from django.shortcuts import get_object_or_404, render

from .models import SitePage, SitePerson, ExchangeProgram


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



def exchange_catalog(request):
    """Каталог программ обмена с фильтрацией и сортировкой"""
    queryset = ExchangeProgram.objects.all()

    # Фильтрация
    country = request.GET.get('country', '').strip()
    status = request.GET.get('status', '')
    semester = request.GET.get('semester', '')
    search = request.GET.get('q', '').strip()

    if country:
        queryset = queryset.filter(country__icontains=country)
    if status:
        queryset = queryset.filter(status=status)
    if semester:
        queryset = queryset.filter(semester__icontains=semester)
    if search:
        queryset = queryset.filter(
            Q(country__icontains=search) |
            Q(university__icontains=search) |
            Q(city__icontains=search) |
            Q(description__icontains=search)
        )

    # Сортировка
    sort = request.GET.get('sort', '-deadline')
    allowed_sorts = {
        'country', '-country',
        'university', '-university',
        'deadline', '-deadline',
        'places', '-places',
        'semester', '-semester',
    }
    if sort not in allowed_sorts:
        sort = '-deadline'
    queryset = queryset.order_by(sort)

    # Для выпадающих списков фильтров
    countries = ExchangeProgram.objects.values_list('country', flat=True).distinct()
    semesters = ExchangeProgram.objects.values_list('semester', flat=True).distinct()
    status_choices = ExchangeProgram.STATUS_CHOICES

    return render(request, 'app2_content_site/exchange_catalog.html', {
        'programs': queryset,
        'countries': sorted(set(countries)),
        'semesters': sorted(set(semesters)),
        'status_choices': status_choices,
        'country': country,
        'status': status,
        'semester': semester,
        'search': search,
        'sort': sort,
    })