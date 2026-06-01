from django.core.management.base import BaseCommand

from app2_content_site.models import SitePage


class Command(BaseCommand):
    help = "Создаёт демо-страницы для приложения 2, если их ещё нет."

    def handle(self, *args, **options):
        pages = [
            {
                "slug": "about",
                "title": "О проекте",
                "sort_order": 1,
                "content": (
                    "Это учебный сайт: текст каждой страницы хранится в базе данных "
                    "и редактируется через админ-панель Django."
                ),
            },
            {
                "slug": "program",
                "title": "Образовательная программа",
                "sort_order": 2,
                "content": (
                    "Здесь можно разместить описание вашей образовательной программы. "
                    "Замените этот текст своим из контрольной работы."
                ),
            },
            {
                "slug": "contacts",
                "title": "Контакты",
                "sort_order": 3,
                "content": "Контактные данные и ссылки — уникальное содержание этой страницы в БД.",
            },
        ]
        created = 0
        for data in pages:
            _, was_created = SitePage.objects.get_or_create(
                slug=data["slug"],
                defaults=data,
            )
            if was_created:
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Готово. Новых страниц: {created}."))
