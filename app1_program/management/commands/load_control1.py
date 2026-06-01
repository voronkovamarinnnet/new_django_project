from pathlib import Path

from django.conf import settings
from django.core.files import File
from django.core.management.base import BaseCommand
from django.db import transaction

from app1_program.control1_data import PROGRAM_DATA
from app1_program.models import AboutMe, Classmate, EducationalProgram, Supervisor
from app2_content_site.models import SitePage, SitePerson
from app3_portfolio.models import Publication, TeamMember


def _photo_path(relative: str) -> Path:
    return Path(settings.CONTROL1_STATIC_ROOT) / relative


def _attach_photo(instance, field_name: str, relative: str, stdout) -> bool:
    path = _photo_path(relative)
    if not path.is_file():
        stdout.write(f"  Файл не найден (положите в django_site/static/): {relative}")
        return False
    with path.open("rb") as f:
        getattr(instance, field_name).save(path.name, File(f), save=True)
    return True


class Command(BaseCommand):
    help = "Загружает данные контрольной №1 из control1_data и фото из django_site/static/"

    @transaction.atomic
    def handle(self, *args, **options):
        data = PROGRAM_DATA
        static_root = Path(settings.CONTROL1_STATIC_ROOT)
        if not static_root.is_dir():
            self.stderr.write(
                self.style.ERROR(f"Папка не найдена: {static_root}")
            )
            return

        # --- Приложение 1 ---
        program, _ = EducationalProgram.objects.update_or_create(
            pk=1,
            defaults={
                "title": data["program"]["title"],
                "description": data["program"]["description"],
            },
        )

        AboutMe.objects.all().delete()
        student = AboutMe.objects.create(
            full_name=data["student"]["name"],
            email=data["student"]["email"],
            phone=data["student"].get("phone", ""),
            bio=data["program"]["description"][:500],
        )
        _attach_photo(student, "photo", data["student"]["photo"], self.stdout)

        Supervisor.objects.all().delete()
        for key in ("leader", "manager"):
            person = data[key]
            sup = Supervisor.objects.create(
                full_name=person["name"],
                email=person["email"],
                position=person.get("position", ""),
            )
            _attach_photo(sup, "photo", person["photo"], self.stdout)

        Classmate.objects.all().delete()
        for mate in data["classmates"]:
            cm = Classmate.objects.create(
                full_name=mate["name"],
                email=mate["email"],
                phone=mate.get("phone", ""),
            )
            _attach_photo(cm, "photo", mate["photo"], self.stdout)

        # --- Приложение 2: страницы и участники ---
        SitePage.objects.update_or_create(
            slug="program",
            defaults={
                "title": data["program"]["title"],
                "sort_order": 2,
                "content": data["program"]["description"],
            },
        )
        SitePage.objects.update_or_create(
            slug="about",
            defaults={
                "title": "Обо мне",
                "sort_order": 1,
                "content": (
                    f"{data['student']['name']}\n"
                    f"Email: {data['student']['email']}\n"
                    f"Телефон: {data['student'].get('phone', '')}"
                ),
            },
        )

        SitePerson.objects.all().delete()
        people = [
            (data["student"], "Студент", "Санкт-Петербург"),
            (data["leader"], data["leader"].get("position", "Руководитель"), ""),
            (data["manager"], data["manager"].get("position", "Менеджер"), ""),
        ]
        for mate in data["classmates"]:
            people.append((mate, "Сокурсник", "Санкт-Петербург"))

        for person, role, city in people:
            sp = SitePerson.objects.create(
                full_name=person["name"],
                email=person["email"],
                phone=person.get("phone", ""),
                role=role,
                city=city,
            )
            _attach_photo(sp, "photo", person["photo"], self.stdout)

        # --- Приложение 3 ---
        TeamMember.objects.all().delete()
        Publication.objects.filter(title=data["program"]["title"]).delete()

        author = TeamMember.objects.create(
            full_name=data["student"]["name"],
            email=data["student"]["email"],
            phone=data["student"].get("phone", ""),
            specialty="Студент",
            is_active=True,
        )
        _attach_photo(author, "photo", data["student"]["photo"], self.stdout)

        for key in ("leader", "manager"):
            person = data[key]
            tm = TeamMember.objects.create(
                full_name=person["name"],
                email=person["email"],
                specialty=person.get("position", ""),
                is_active=True,
            )
            _attach_photo(tm, "photo", person["photo"], self.stdout)

        for mate in data["classmates"]:
            tm = TeamMember.objects.create(
                full_name=mate["name"],
                email=mate["email"],
                phone=mate.get("phone", ""),
                specialty="Сокурсник",
                is_active=True,
            )
            _attach_photo(tm, "photo", mate["photo"], self.stdout)

        Publication.objects.create(
            title=data["program"]["title"],
            summary=data["program"]["description"][:300],
            body=data["program"]["description"],
            category="Образование",
            author=author,
        )

        self.stdout.write(self.style.SUCCESS(
            f"Данные загружены. Программа: «{program.title}». "
            f"Фото ищутся в {static_root / 'img'}"
        ))
