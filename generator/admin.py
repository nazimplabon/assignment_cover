from django.contrib import admin
from .models import UniversityLogo, Submission


@admin.register(UniversityLogo)
class UniversityLogoAdmin(admin.ModelAdmin):

    list_display = (
        "university_name",
        "active",
        "created_at",
    )

    list_filter = (
        "active",
    )

    search_fields = (
        "university_name",
    )

    list_editable = (
        "active",
    )


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):

    list_display = (
        "submitted_by_name",
        "roll",
        "email",
        "university",
        "submitted_to_name",
        "title",
        "created_at",
    )

    list_filter = (
        "university",
        "created_at",
    )

    search_fields = (
        "submitted_by_name",
        "roll",
        "email",
        "submitted_to_name",
        "title",
    )

    readonly_fields = (
        "created_at",
    )

    ordering = (
        "-created_at",
    )