from django.contrib import admin

from .models import Publication, TeamMember


@admin.register(TeamMember)
class TeamMemberAdmin(admin.ModelAdmin):
    list_display = ("full_name", "specialty", "email", "is_active")
    list_filter = ("is_active", "specialty")
    search_fields = ("full_name", "email")


@admin.register(Publication)
class PublicationAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "author", "published_at", "views_count")
    list_filter = ("category", "published_at")
    search_fields = ("title", "summary", "body")
    autocomplete_fields = ("author",)
