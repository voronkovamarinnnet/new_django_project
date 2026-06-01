from django.db import models


class TeamMember(models.Model):
    """Участник проекта: данные контрольной (фото, ФИО, email)."""

    photo = models.ImageField("Фото", upload_to="app3/photos/", blank=True)
    full_name = models.CharField("ФИО", max_length=200)
    email = models.EmailField("Email")
    phone = models.CharField("Телефон", max_length=30, blank=True)
    specialty = models.CharField("Специализация", max_length=150, blank=True)
    is_active = models.BooleanField("Активен", default=True)

    class Meta:
        verbose_name = "Участник команды"
        verbose_name_plural = "Участники команды"
        ordering = ["full_name"]

    def __str__(self):
        return self.full_name


class Publication(models.Model):
    """Оригинальный контент сайта — хранится в таблице БД."""

    title = models.CharField("Название", max_length=250)
    summary = models.TextField("Краткое описание")
    body = models.TextField("Полный текст", blank=True)
    category = models.CharField("Категория", max_length=100, blank=True)
    author = models.ForeignKey(
        TeamMember,
        verbose_name="Автор",
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="publications",
    )
    published_at = models.DateField("Дата публикации", null=True, blank=True)
    views_count = models.PositiveIntegerField("Просмотры", default=0)

    class Meta:
        verbose_name = "Публикация"
        verbose_name_plural = "Публикации"
        ordering = ["-published_at", "title"]

    def __str__(self):
        return self.title
