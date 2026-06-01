from django.contrib import admin

from .models import SitePage, SitePerson


@admin.register(SitePage)
class SitePageAdmin(admin.ModelAdmin):
    list_display = ("title", "slug", "is_published", "sort_order", "updated_at")
    list_editable = ("is_published", "sort_order")
    list_filter = ("is_published",)
    search_fields = ("title", "slug", "content")
    prepopulated_fields = {"slug": ("title",)}
    ordering = ("sort_order", "title")
    fieldsets = (
        (None, {"fields": ("title", "slug", "is_published", "sort_order")}),
        ("Содержание", {"fields": ("content",)}),
    )


@admin.register(SitePerson)
class SitePersonAdmin(admin.ModelAdmin):
    list_display = ("full_name", "role", "city", "email", "phone")
    list_filter = ("role", "city")
    search_fields = ("full_name", "email", "role", "city")
    ordering = ("full_name",)
