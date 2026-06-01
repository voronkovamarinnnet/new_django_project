from django.contrib import admin

from .models import AboutMe, Classmate, EducationalProgram, ProgramReview, Supervisor


@admin.register(EducationalProgram)
class EducationalProgramAdmin(admin.ModelAdmin):
    list_display = ("title",)


@admin.register(AboutMe)
class AboutMeAdmin(admin.ModelAdmin):
    list_display = ("full_name", "email", "phone")
    search_fields = ("full_name", "email")


@admin.register(Supervisor)
class SupervisorAdmin(admin.ModelAdmin):
    list_display = ("full_name", "position", "email")
    search_fields = ("full_name", "email", "position")


@admin.register(Classmate)
class ClassmateAdmin(admin.ModelAdmin):
    list_display = ("full_name", "group_name", "email", "phone")
    list_filter = ("group_name",)
    search_fields = ("full_name", "email")


@admin.register(ProgramReview)
class ProgramReviewAdmin(admin.ModelAdmin):
    list_display = ("author_nickname", "rating", "created_at")
    list_filter = ("rating", "created_at")
    search_fields = ("author_nickname", "content")
    ordering = ("-created_at",)
