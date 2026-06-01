from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class EducationalProgram(models.Model):
    """Образовательная программа (контрольная №1)."""

    title = models.CharField("Название", max_length=200)
    description = models.TextField("Описание")

    class Meta:
        verbose_name = "Образовательная программа"
        verbose_name_plural = "Образовательные программы"

    def __str__(self):
        return self.title


class PersonBase(models.Model):
    """Базовая модель для контрольной: фото, ФИО, email, телефон."""

    photo = models.ImageField("Фото", upload_to="app1/photos/", blank=True)
    full_name = models.CharField("ФИО", max_length=200)
    email = models.EmailField("Email")
    phone = models.CharField("Телефон", max_length=30, blank=True)

    class Meta:
        abstract = True
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name


class AboutMe(PersonBase):
    """Сведения обо мне."""

    bio = models.TextField("О себе", blank=True)

    class Meta(PersonBase.Meta):
        verbose_name = "Обо мне"
        verbose_name_plural = "Обо мне"


class Supervisor(PersonBase):
    """Руководство образовательной программы."""

    position = models.CharField("Должность", max_length=200, blank=True)

    class Meta(PersonBase.Meta):
        verbose_name = "Руководитель"
        verbose_name_plural = "Руководство"


class Classmate(PersonBase):
    """Сокурсники."""

    group_name = models.CharField("Группа", max_length=50, blank=True)

    class Meta(PersonBase.Meta):
        verbose_name = "Сокурсник"
        verbose_name_plural = "Сокурсники"


class ProgramReview(models.Model):
    """Отзыв об образовательной программе."""

    author_nickname = models.CharField("Ник комментатора", max_length=100)
    content = models.TextField("Содержание отзыва")
    rating = models.PositiveSmallIntegerField(
        "Оценка (1–10)",
        validators=[MinValueValidator(1), MaxValueValidator(10)],
    )
    created_at = models.DateTimeField("Дата отправки", auto_now_add=True)

    class Meta:
        verbose_name = "Отзыв о программе"
        verbose_name_plural = "Отзывы о программе"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.author_nickname} — {self.rating}/10"
