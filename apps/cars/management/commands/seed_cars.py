from django.core.management.base import BaseCommand
from django.core.files.base import ContentFile
from django.db import transaction

from apps.cars.models import CarBrand, CarModel, CarGeneration, Car, CarImage


class Command(BaseCommand):
    help = "Заполняет тестовые данные автомобилей"

    @transaction.atomic
    def handle(self, *args, **options):
        brands_data = [
            {"name": "Toyota", "position": 1},
            {"name": "BMW", "position": 2},
            {"name": "Mercedes-Benz", "position": 3},
            {"name": "Hyundai", "position": 4},
            {"name": "Kia", "position": 5},
        ]

        brands = {}

        for item in brands_data:
            brand, _ = CarBrand.objects.get_or_create(
                name=item["name"],
                defaults={
                    "position": item["position"],
                }
            )
            brands[item["name"]] = brand

        models_data = [
            {"brand": "Toyota", "name": "Camry"},
            {"brand": "Toyota", "name": "RAV4"},
            {"brand": "BMW", "name": "X5"},
            {"brand": "BMW", "name": "5 Series"},
            {"brand": "Mercedes-Benz", "name": "E-Class"},
            {"brand": "Hyundai", "name": "Sonata"},
            {"brand": "Kia", "name": "K5"},
        ]

        models = {}

        for item in models_data:
            car_model, _ = CarModel.objects.get_or_create(
                brand=brands[item["brand"]],
                name=item["name"],
            )
            models[f'{item["brand"]} {item["name"]}'] = car_model

        generations_data = [
            {"model": "Toyota Camry", "name": "XV70"},
            {"model": "Toyota RAV4", "name": "XA50"},
            {"model": "BMW X5", "name": "G05"},
            {"model": "BMW 5 Series", "name": "G30"},
            {"model": "Mercedes-Benz E-Class", "name": "W213"},
            {"model": "Hyundai Sonata", "name": "DN8"},
            {"model": "Kia K5", "name": "DL3"},
        ]

        generations = {}

        for item in generations_data:
            generation, _ = CarGeneration.objects.get_or_create(
                car_model=models[item["model"]],
                name=item["name"],
            )
            generations[f'{item["model"]} {item["name"]}'] = generation

        cars_data = [
            {
                "title": "Toyota Camry 2022",
                "brand": "Toyota",
                "model": "Toyota Camry",
                "generation": "Toyota Camry XV70",
                "price": 2450000,
                "year": 2022,
                "mileage": 48000,
                "country": "Корея",
                "body_type": "sedan",
                "engine": "2.5 л, бензин",
                "power": 204,
                "fuel_consumption": "7.1 л/100 км",
                "trunk_volume": "524 л",
                "cylinders": 4,
                "drive": "передний",
                "transmission": "автомат",
                "color": "Natural Titanium",
                "condition": "used",
                "description": "Надёжный седан с хорошей комплектацией, проверенной историей и отличным состоянием.",
                "is_featured": True,
            },
            {
                "title": "BMW X5 2021",
                "brand": "BMW",
                "model": "BMW X5",
                "generation": "BMW X5 G05",
                "price": 1564400,
                "year": 2021,
                "mileage": 12500,
                "country": "Корея",
                "body_type": "suv",
                "engine": "3.0 л, бензин",
                "power": 340,
                "fuel_consumption": "9.2 л/100 км",
                "trunk_volume": "650 л",
                "cylinders": 6,
                "drive": "полный",
                "transmission": "автомат",
                "color": "Black Sapphire",
                "condition": "used",
                "description": "Премиальный кроссовер с полным приводом, мощным двигателем и комфортным салоном.",
                "is_featured": True,
            },
            {
                "title": "Mercedes-Benz E-Class 2020",
                "brand": "Mercedes-Benz",
                "model": "Mercedes-Benz E-Class",
                "generation": "Mercedes-Benz E-Class W213",
                "price": 3200000,
                "year": 2020,
                "mileage": 39000,
                "country": "Корея",
                "body_type": "sedan",
                "engine": "2.0 л, бензин",
                "power": 197,
                "fuel_consumption": "7.5 л/100 км",
                "trunk_volume": "540 л",
                "cylinders": 4,
                "drive": "задний",
                "transmission": "автомат",
                "color": "Белый",
                "condition": "used",
                "description": "Бизнес-седан с высоким уровнем комфорта, красивым салоном и надёжной комплектацией.",
                "is_featured": False,
            },
            {
                "title": "Hyundai Sonata 2023",
                "brand": "Hyundai",
                "model": "Hyundai Sonata",
                "generation": "Hyundai Sonata DN8",
                "price": 2100000,
                "year": 2023,
                "mileage": 0,
                "country": "Корея",
                "body_type": "sedan",
                "engine": "2.0 л, бензин",
                "power": 160,
                "fuel_consumption": "8.0 л/100 км",
                "trunk_volume": "510 л",
                "cylinders": 4,
                "drive": "передний",
                "transmission": "автомат",
                "color": "Серый",
                "condition": "new",
                "description": "Новый автомобиль с современным дизайном, экономичным двигателем и комфортной посадкой.",
                "is_featured": True,
            },
            {
                "title": "Kia K5 2022",
                "brand": "Kia",
                "model": "Kia K5",
                "generation": "Kia K5 DL3",
                "price": 1980000,
                "year": 2022,
                "mileage": 22000,
                "country": "Корея",
                "body_type": "sedan",
                "engine": "2.0 л, бензин",
                "power": 150,
                "fuel_consumption": "7.8 л/100 км",
                "trunk_volume": "510 л",
                "cylinders": 4,
                "drive": "передний",
                "transmission": "автомат",
                "color": "Синий",
                "condition": "used",
                "description": "Стильный седан с хорошей комплектацией, просторным салоном и приятной динамикой.",
                "is_featured": False,
            },
            {
                "title": "Toyota RAV4 2024",
                "brand": "Toyota",
                "model": "Toyota RAV4",
                "generation": "Toyota RAV4 XA50",
                "price": 3600000,
                "year": 2024,
                "mileage": 0,
                "country": "Корея",
                "body_type": "suv",
                "engine": "2.5 л, гибрид",
                "power": 218,
                "fuel_consumption": "5.8 л/100 км",
                "trunk_volume": "580 л",
                "cylinders": 4,
                "drive": "полный",
                "transmission": "вариатор",
                "color": "Черный",
                "condition": "new",
                "description": "Новый гибридный кроссовер с экономичным расходом, полным приводом и большим багажником.",
                "is_featured": True,
            },
        ]

        for item in cars_data:
            car, created = Car.objects.get_or_create(
                title=item["title"],
                defaults={
                    "brand": brands[item["brand"]],
                    "model": models[item["model"]],
                    "generation": generations[item["generation"]],
                    "price": item["price"],
                    "year": item["year"],
                    "mileage": item["mileage"],
                    "country": item["country"],
                    "body_type": item["body_type"],
                    "engine": item["engine"],
                    "power": item["power"],
                    "fuel_consumption": item["fuel_consumption"],
                    "trunk_volume": item["trunk_volume"],
                    "cylinders": item["cylinders"],
                    "drive": item["drive"],
                    "transmission": item["transmission"],
                    "color": item["color"],
                    "condition": item["condition"],
                    "description": item["description"],
                    "is_featured": item["is_featured"],
                    "is_active": True,
                }
            )

            if created:
                image = CarImage.objects.create(
                    car=car,
                    is_main=True,
                )

                image.image.save(
                    f"{car.id}_placeholder.txt",
                    ContentFile("Здесь будет фото автомобиля"),
                    save=True
                )

        self.stdout.write(
            self.style.SUCCESS("Данные автомобилей успешно добавлены")
        )