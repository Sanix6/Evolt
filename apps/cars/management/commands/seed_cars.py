import json
import requests

from django.core.files.base import ContentFile
from django.core.management.base import BaseCommand

from apps.cars.models import CarBrand, CarModel, Car, CarImage
from apps.cars.choices import BODY_CHOICES, CONDITION_USED


MAX_IMAGES_PER_CAR = 5


def to_int(value, default=0):
    try:
        return int(float(str(value)))
    except Exception:
        return default


def get_year(item):
    if item.get("produce_date"):
        return to_int(str(item["produce_date"])[:4])
    if item.get("year_name"):
        return to_int(str(item["year_name"]).split(".")[0])
    if item.get("regdate"):
        return to_int(str(item["regdate"]).split(".")[0])
    return 2021


def normalize_body(body):
    body = (body or "").strip().lower()

    for value, label in BODY_CHOICES:
        if body == str(value).lower() or body == str(label).lower():
            return value

    for value, label in BODY_CHOICES:
        value_l = str(value).lower()
        label_l = str(label).lower()

        if "suv" in body and ("suv" in value_l or "suv" in label_l):
            return value
        if "sedan" in body and ("sedan" in value_l or "седан" in label_l):
            return value
        if "hatchback" in body and ("hatchback" in value_l or "хэтч" in label_l):
            return value
        if "mpv" in body and ("mpv" in value_l or "минивэн" in label_l):
            return value
        if "pickup" in body and ("pickup" in value_l or "пикап" in label_l):
            return value

    return BODY_CHOICES[0][0]


def download_image(url):
    try:
        response = requests.get(
            url,
            timeout=20,
            headers={"User-Agent": "Mozilla/5.0"},
        )
        response.raise_for_status()
        return response.content
    except Exception:
        return None


class Command(BaseCommand):
    help = "Импорт автомобилей Che168 из JSON с мгновенным сохранением"

    def add_arguments(self, parser):
        parser.add_argument("json_path", type=str)

    def handle(self, *args, **options):
        json_path = options["json_path"]

        with open(json_path, "r", encoding="utf-8") as file:
            cars = json.load(file)

        created_cars = 0
        skipped_cars = 0
        created_images = 0

        for index, item in enumerate(cars, start=1):
            source_id = str(item.get("source_id") or item.get("infoid"))

            if not source_id:
                skipped_cars += 1
                continue

            exists = Car.objects.filter(
                description__icontains=f"source_id: {source_id}"
            ).exists()

            if exists:
                skipped_cars += 1
                self.stdout.write(f"[{index}/{len(cars)}] skipped exists source_id={source_id}")
                continue

            brand_name = (item.get("brand_name") or "").strip()
            model_name = (item.get("series_name") or "").strip()

            if not brand_name or not model_name:
                skipped_cars += 1
                continue

            brand, _ = CarBrand.objects.get_or_create(
                name=brand_name,
                defaults={"logo": ""}
            )

            car_model, _ = CarModel.objects.get_or_create(
                brand=brand,
                name=model_name
            )

            description = f"""
source_id: {source_id}
source_url: {item.get("source_url", "")}
city: {item.get("city", "")}
fuel_type: {item.get("fuel_type", "")}
vin: {item.get("vin", "")}
export_fee: {item.get("export_fee", "")}
port_fee: {item.get("port_fee", "")}
spec_name: {item.get("spec_name", "")}
""".strip()

            car = Car.objects.create(
                brand=brand,
                model=car_model,
                generation=None,
                title=item.get("title") or f"{brand_name} {model_name}",
                price=to_int(item.get("price")),
                year=get_year(item),
                mileage=to_int(item.get("mileage")),
                country="Китай",
                body_type=normalize_body(item.get("body_type")),
                engine=item.get("engine") or item.get("fuel_type") or "-",
                drive=item.get("drive_type") or "-",
                transmission=item.get("gearbox") or "-",
                color=item.get("color") or "",
                condition=CONDITION_USED,
                description=description,
                is_active=True,
                is_featured=False,
            )

            image_urls = (item.get("image_urls") or [])[:MAX_IMAGES_PER_CAR]
            images_for_this_car = 0

            for img_index, image_url in enumerate(image_urls):
                image_content = download_image(image_url)

                if not image_content:
                    continue

                car_image = CarImage(
                    car=car,
                    is_main=img_index == 0,
                )

                filename = f"{source_id}_{img_index + 1}.jpg"

                car_image.image.save(
                    filename,
                    ContentFile(image_content),
                    save=True,
                )

                images_for_this_car += 1
                created_images += 1

            created_cars += 1

            self.stdout.write(
                self.style.SUCCESS(
                    f"[{index}/{len(cars)}] imported car={car.id}, images={images_for_this_car}"
                )
            )

        self.stdout.write(self.style.SUCCESS("IMPORT FINISHED"))
        self.stdout.write(f"Created cars: {created_cars}")
        self.stdout.write(f"Skipped cars: {skipped_cars}")
        self.stdout.write(f"Created images: {created_images}")