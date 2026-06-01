from django.db import models
from django.urls import reverse


class SitePage(models.Model):
    """Уникальное содержание каждой страницы сайта (хранится в БД)."""

    slug = models.SlugField("URL-имя", max_length=80, unique=True)
    title = models.CharField("Заголовок", max_length=200)
    content = models.TextField("Содержание страницы")
    is_published = models.BooleanField("Опубликовано", default=True)
    sort_order = models.PositiveSmallIntegerField("Порядок в меню", default=0)
    updated_at = models.DateTimeField("Обновлено", auto_now=True)

    class Meta:
        verbose_name = "Страница сайта"
        verbose_name_plural = "Страницы сайта"
        ordering = ["sort_order", "title"]

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse("app2:page", kwargs={"slug": self.slug})


class SitePerson(models.Model):
    """Данные контрольной: фото, ФИО, email (для таблицы с фильтрацией)."""

    photo = models.ImageField("Фото", upload_to="app2/photos/", blank=True)
    full_name = models.CharField("ФИО", max_length=200)
    email = models.EmailField("Email")
    phone = models.CharField("Телефон", max_length=30, blank=True)
    role = models.CharField("Роль", max_length=100, blank=True)
    city = models.CharField("Город", max_length=100, blank=True)

    class Meta:
        verbose_name = "Участник (контрольная)"
        verbose_name_plural = "Участники (контрольная)"
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name
