from django.db import models
from django.db.models import Max
from .choices import *
from decimal import Decimal, ROUND_HALF_UP

class CarBrand(models.Model):
    name = models.CharField(max_length=255, verbose_name="Название марки")
    logo = models.ImageField(upload_to="car_brands/", verbose_name="Логотип")
    position = models.PositiveIntegerField(
        verbose_name="Позиция",
        null=True,
        blank=True
    )

    class Meta:
        verbose_name = "Популярная марка автомобиля"
        verbose_name_plural = "Популярные марки автомобилей"
        ordering = ["position", "name"]

    def save(self, *args, **kwargs):
        if self.position is None:
            max_position = CarBrand.objects.aggregate(
                max_position=Max("position")
            )["max_position"]

            self.position = (max_position or 0) + 1

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name



class CarModel(models.Model):
    brand = models.ForeignKey(
        CarBrand,
        on_delete=models.CASCADE,
        related_name="models",
        verbose_name="Марка"
    )
    name = models.CharField(max_length=255, verbose_name="Модель")

    class Meta:
        verbose_name = "Модель автомобиля"
        verbose_name_plural = "Модели автомобилей"
        ordering = ["brand__name", "name"]

    def __str__(self):
        return f"{self.brand.name} {self.name}"
    

class CarGeneration(models.Model):
    car_model = models.ForeignKey(
        CarModel,
        on_delete=models.CASCADE,
        related_name="generations",
        verbose_name="Модель"
    )
    name = models.CharField(
        max_length=255,
        verbose_name="Поколение",
        help_text="Например: XV70, W222, F10"
    )

    class Meta:
        verbose_name = "Поколение автомобиля"
        verbose_name_plural = "Поколения автомобилей"
        ordering = ["car_model__brand__name", "car_model__name", "name"]

    def __str__(self):
        return f"{self.car_model} {self.name}"
    


class Car(models.Model):
    brand = models.ForeignKey(
        CarBrand,
        on_delete=models.PROTECT,
        related_name="cars",
        verbose_name="Марка"
    )
    model = models.ForeignKey(
        CarModel,
        on_delete=models.PROTECT,
        related_name="cars",
        verbose_name="Модель"
    )
    generation = models.ForeignKey(
        CarGeneration,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="cars",
        verbose_name="Поколение"
    )

    title = models.CharField(
        max_length=255,
        verbose_name="Название",
        help_text="Например: Toyota Camry 2022"
    )

    price_to = models.PositiveIntegerField(verbose_name="Цена c cайта")
    price = models.PositiveIntegerField(verbose_name="Итоговая цена", null=True, blank=True)
    year = models.PositiveIntegerField(verbose_name="Год выпуска")
    mileage = models.PositiveIntegerField(
        default=0,
        verbose_name="Пробег, км"
    )

    country = models.CharField(
        max_length=100,
        default="Корея",
        verbose_name="Страна"
    )

    body_type = models.CharField(
        max_length=50,
        choices=BODY_CHOICES,
        verbose_name="Кузов"
    )

    engine = models.CharField(
        max_length=100,
        verbose_name="Двигатель",
        help_text="Например: 2.5 л, бензин"
    )

    power = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Мощность, л.с."
    )

    fuel_consumption = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Расход"
    )

    trunk_volume = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Объём багажника"
    )

    cylinders = models.PositiveIntegerField(
        null=True,
        blank=True,
        verbose_name="Количество цилиндров"
    )

    drive = models.CharField(
        max_length=100,
        verbose_name="Привод",
        help_text="Например: передний, задний, полный"
    )

    transmission = models.CharField(
        max_length=100,
        verbose_name="Коробка",
        help_text="Например: автомат, механика"
    )

    color = models.CharField(
        max_length=100,
        null=True,
        blank=True,
        verbose_name="Цвет"
    )

    condition = models.CharField(
        max_length=20,
        choices=CONDITION_CHOICES,
        default=CONDITION_USED,
        verbose_name="Состояние"
    )

    description = models.TextField(
        null=True,
        blank=True,
        verbose_name="Описание"
    )

    source_id = models.CharField(max_length=100, unique=True, null=True, blank=True)
    source_url = models.URLField(null=True, blank=True)
    is_active = models.BooleanField(default=True, verbose_name="Активен")
    is_featured = models.BooleanField(default=False, verbose_name="Популярный")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Автомобиль"
        verbose_name_plural = "Автомобили"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["is_active", "-created_at"]),
            models.Index(fields=["condition"]),
            models.Index(fields=["brand"]),
            models.Index(fields=["model"]),
            models.Index(fields=["generation"]),
        ]

    def save(self, *args, **kwargs):
        if self.price_to:
            self.price = int(
                (Decimal(self.price_to) * Decimal("1.10"))
                .quantize(Decimal("1"), rounding=ROUND_HALF_UP)
            )

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title



class CarImage(models.Model):
    car = models.ForeignKey(
        Car,
        on_delete=models.CASCADE,
        related_name="images",
        verbose_name="Автомобиль"
    )
    image = models.ImageField(
        upload_to="cars/",
        verbose_name="Фото"
    )
    image_url = models.URLField(max_length=1000, blank=True, null=True)
    is_main = models.BooleanField(
        default=False,
        verbose_name="Главное фото"
    )
    position = models.PositiveIntegerField(default=0)

    class Meta:
        verbose_name = "Фото автомобиля"
        verbose_name_plural = "Фото автомобилей"

    def __str__(self):
        return f"Фото {self.car.title}"
    
from django.db import models


class LeadRequest(models.Model):
    STATUS_NEW = "new"
    STATUS_DONE = "done"

    STATUS_CHOICES = (
        (STATUS_NEW, "Новая"),
        (STATUS_DONE, "Обработана"),
    )

    name = models.CharField(max_length=255, verbose_name="Имя")
    phone = models.CharField(max_length=50, verbose_name="Телефон")

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_NEW,
        verbose_name="Статус"
    )

    telegram_message_id = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        verbose_name="ID сообщения в Telegram"
    )

    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата заявки")

    class Meta:
        verbose_name = "Заявка"
        verbose_name_plural = "Заявки"
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.phone}"