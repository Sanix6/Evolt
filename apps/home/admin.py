from django.contrib import admin
from unfold.admin import ModelAdmin
from django.utils.html import format_html


from .models import *


@admin.register(CompanyAdvantage)
class CompanyAdvantageAdmin(ModelAdmin):
    list_display = (
        "id",
        "badge",
        "title",
    )
    search_fields = (
        "badge",
        "title",
        "description",
    )
    ordering = (
        "id",
    )

@admin.register(AboutCompanyCard)
class AboutCompanyCardAdmin(ModelAdmin):
    list_display = (
        "id",
        "image_preview",
        "title",
    )
    search_fields = (
        "title",
        "description",
    )
    readonly_fields = (
        "image_preview",
    )
    ordering = (
        "id",
    )

    @admin.display(description="Фото")
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="90" height="60" style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "-"
    


@admin.register(FAQ)
class FAQAdmin(ModelAdmin):
    list_display = (
        "id",
        "question",
    )
    search_fields = (
        "question",
        "answer",
    )
    ordering = (
        "id",
    )