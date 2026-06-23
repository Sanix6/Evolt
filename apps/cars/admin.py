from django.contrib import admin
from django.utils.html import format_html
from unfold.admin import ModelAdmin, TabularInline

from .models import (
    CarBrand,
    CarModel,
    CarGeneration,
    Car,
    CarImage,
    LeadRequest
)


@admin.register(CarBrand)
class CarBrandAdmin(ModelAdmin):
    list_display = (
        "id",
        "logo_preview",
        "name",
        "position",
    )
    list_editable = (
        "position",
    )
    search_fields = (
        "name",
    )
    readonly_fields = (
        "logo_preview",
    )
    ordering = (
        "position",
        "name",
    )

    @admin.display(description="Логотип")
    def logo_preview(self, obj):
        if obj.logo:
            return format_html(
                '<img src="{}" width="60" height="40" style="object-fit:contain;border-radius:6px;" />',
                obj.logo.url
            )
        return "-"


@admin.register(CarModel)
class CarModelAdmin(ModelAdmin):
    list_display = (
        "id",
        "brand",
        "name",
    )
    list_filter = (
        "brand",
    )
    search_fields = (
        "brand__name",
        "name",
    )
    autocomplete_fields = (
        "brand",
    )
    ordering = (
        "brand__name",
        "name",
    )


@admin.register(CarGeneration)
class CarGenerationAdmin(ModelAdmin):
    list_display = (
        "id",
        "car_model",
        "name",
    )
    list_filter = (
        "car_model__brand",
        "car_model",
    )
    search_fields = (
        "car_model__brand__name",
        "car_model__name",
        "name",
    )
    autocomplete_fields = (
        "car_model",
    )
    ordering = (
        "car_model__brand__name",
        "car_model__name",
        "name",
    )


class CarImageInline(TabularInline):
    model = CarImage
    extra = 1
    fields = (
        "image",
        "image_preview",
        "is_main",
    )
    readonly_fields = (
        "image_preview",
    )

    @admin.display(description="Фото")
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="120" height="80" style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "-"


@admin.register(Car)
class CarAdmin(ModelAdmin):
    list_display = (
        "id",
        "main_image_preview",
        "title",
        "brand",
        "model",
        "year",
        "price",
        "condition",
        "is_featured",
        "is_active",
        "created_at",
    )
    list_editable = (
        "is_featured",
        "is_active",
    )
    list_filter = (
        "brand",
        "model",
        "generation",
        "condition",
        "body_type",
        "is_featured",
        "is_active",
        "year",
    )
    search_fields = (
        "title",
        "brand__name",
        "model__name",
        "generation__name",
        "country",
        "color",
    )
    autocomplete_fields = (
        "brand",
        "model",
        "generation",
    )
    readonly_fields = (
        "main_image_preview",
        "created_at",
    )
    inlines = (
        CarImageInline,
    )
    ordering = (
        "-created_at",
    )

    fieldsets = (
        (
            "Основная информация",
            {
                "fields": (
                    "title",
                    "brand",
                    "model",
                    "generation",
                    "price",
                    "condition",
                    "is_featured",
                    "is_active",
                )
            },
        ),
        (
            "Характеристики",
            {
                "fields": (
                    "year",
                    "mileage",
                    "country",
                    "body_type",
                    "engine",
                    "power",
                    "fuel_consumption",
                    "trunk_volume",
                    "cylinders",
                    "drive",
                    "transmission",
                    "color",
                )
            },
        ),
        (
            "Описание",
            {
                "fields": (
                    "description",
                )
            },
        ),
        (
            "Системные данные",
            {
                "fields": (
                    "main_image_preview",
                    "created_at",
                )
            },
        ),
    )

    @admin.display(description="Главное фото")
    def main_image_preview(self, obj):
        main_image = obj.images.filter(is_main=True).first()

        if not main_image:
            main_image = obj.images.first()

        if main_image and main_image.image:
            return format_html(
                '<img src="{}" width="100" height="70" style="object-fit:cover;border-radius:8px;" />',
                main_image.image.url
            )

        return "-"


@admin.register(CarImage)
class CarImageAdmin(ModelAdmin):
    list_display = (
        "id",
        "image_preview",
        "car",
        "is_main",
    )
    list_editable = (
        "is_main",
    )
    list_filter = (
        "is_main",
        "car__brand",
    )
    search_fields = (
        "car__title",
        "car__brand__name",
        "car__model__name",
    )
    autocomplete_fields = (
        "car",
    )
    ordering = (
        "car",
        "id",
    )

    @admin.display(description="Фото")
    def image_preview(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="100" height="70" style="object-fit:cover;border-radius:8px;" />',
                obj.image.url
            )
        return "-"
    
@admin.register(LeadRequest)
class LeadRequestAdmin(ModelAdmin):
    list_display = (
        "id",
        "name",
        "phone",
        "status",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
    )

    search_fields = (
        "name",
        "phone",
    )

    readonly_fields = (
        "created_at",
        "telegram_message_id",
    )

    list_editable = (
        "status",
    )

    ordering = (
        "-created_at",
    )

    fieldsets = (
        (
            "Информация о заявке",
            {
                "fields": (
                    "name",
                    "phone",
                    "status",
                )
            },
        ),
        (
            "Служебная информация",
            {
                "fields": (
                    "telegram_message_id",
                    "created_at",
                )
            },
        ),
    )
