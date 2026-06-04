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





class ExchangeProgram(models.Model):
    """Программа международного обмена (каталог)"""

    STATUS_CHOICES = [
        ('open', 'Открыт'),
        ('closed', 'Закрыт'),
        ('limited', 'Ограничено мест'),
    ]

    country = models.CharField("Страна", max_length=100)
    university = models.CharField("Университет", max_length=200)
    city = models.CharField("Город", max_length=100, blank=True)
    semester = models.CharField("Семестр", max_length=50)
    deadline = models.DateField("Дедлайн подачи")
    places = models.PositiveIntegerField("Количество мест", default=1)
    status = models.CharField("Статус", max_length=20, choices=STATUS_CHOICES, default='open')
    description = models.TextField("Описание программы", blank=True)
    university_image = models.ImageField(
        "Фото университета", 
        upload_to="app2/exchange_images/", 
        blank=True, 
        null=True
    )
    created_at = models.DateTimeField("Дата добавления", auto_now_add=True)

    class Meta:
        verbose_name = "Каталог программ обмена"
        verbose_name_plural = "Каталог программ обмена"
        ordering = ['-deadline']

    def __str__(self):
        return f"{self.country}: {self.university} ({self.semester})"