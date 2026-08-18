from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from apps.cars.models import CarBrand, CarModel, CarGeneration, Car, CarImage
from apps.cars.choices import BODY_CHOICES, CONDITION_USED


PARSER_SECRET_TOKEN = "8c9d3b8f-a5f1-4e8d-bf9a-9d2f7c8e1a44"


def to_int(value, default=0):
    try:
        if value is None or value == "":
            return default
        return int(float(str(value).replace(",", "").strip()))
    except Exception:
        return default


def normalize_body(body):
    body = (body or "").strip().lower()

    for value, label in BODY_CHOICES:
        value_l = str(value).lower()
        label_l = str(label).lower()

        if body == value_l or body == label_l:
            return value

        if "suv" in body and "suv" in value_l:
            return value

        if "седан" in body and ("sedan" in value_l or "седан" in label_l):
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


def get_year(data):
    if data.get("produce_date"):
        return to_int(str(data["produce_date"])[:4], 2021)

    if data.get("year_name"):
        return to_int(str(data["year_name"]).replace("年", "")[:4], 2021)

    if data.get("regdate"):
        return to_int(str(data["regdate"]).split("-")[0].split(".")[0], 2021)

    return 2021


def normalize_image_urls(value):
    urls = []
    seen = set()

    if not isinstance(value, list):
        return urls

    for url in value:
        url = str(url or "").strip()

        if not url:
            continue

        if url.startswith("//"):
            url = "https:" + url

        if url.startswith("http") and url not in seen:
            urls.append(url)
            seen.add(url)

    return urls[:20]


class ParserCarImportView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        auth_header = request.headers.get("Authorization", "")

        if auth_header != f"Bearer {PARSER_SECRET_TOKEN}":
            return Response(
                {"detail": "Invalid parser token"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        data = request.data

        source_id = str(data.get("source_id") or data.get("infoid") or "").strip()

        if not source_id:
            return Response(
                {"detail": "source_id is required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        brand_name = (data.get("brand_name") or "").strip()
        model_name = (data.get("series_name") or "").strip()

        if not brand_name or not model_name:
            return Response(
                {"detail": "brand_name and series_name are required"},
                status=status.HTTP_400_BAD_REQUEST,
            )

        brand, _ = CarBrand.objects.get_or_create(
            name=brand_name,
            defaults={"logo": ""},
        )

        car_model, _ = CarModel.objects.get_or_create(
            brand=brand,
            name=model_name,
        )

        generation_name = (
            data.get("generation_name")
            or data.get("spec_name")
            or data.get("year_name")
            or ""
        ).strip()

        generation = None

        if generation_name:
            generation, _ = CarGeneration.objects.get_or_create(
                car_model=car_model,
                name=generation_name,
            )

        options = data.get("options") or []

        if not isinstance(options, list):
            options = []

        description = f"""
{data.get("description_text") or ""}

source_id: {source_id}
source_url: {data.get("source_url", "")}
city: {data.get("city", "")}
fuel_type: {data.get("fuel_type", "")}
vin: {data.get("vin", "")}
export_fee: {data.get("export_fee", "")}
port_fee: {data.get("port_fee", "")}
spec_name: {data.get("spec_name", "")}
dealer_id: {data.get("dealer_id", "")}
options: {", ".join(map(str, options))}
""".strip()

        price_to = to_int(data.get("price_to"), default=0)

        car, created = Car.objects.update_or_create(
            source_id=source_id,
            defaults={
                "brand": brand,
                "model": car_model,
                "generation": generation,
                "title": data.get("title") or f"{brand_name} {model_name}",
                "price_to": price_to,
                "year": get_year(data),
                "mileage": to_int(data.get("mileage"), default=0),
                "country": "Китай",
                "body_type": normalize_body(data.get("body_type")),
                "engine": data.get("engine") or data.get("fuel_type") or "-",
                "drive": data.get("drive_type") or "-",
                "transmission": data.get("gearbox") or "-",
                "color": data.get("color") or "",
                "condition": CONDITION_USED,
                "description": description,
                "source_url": data.get("source_url") or "",
                "is_active": True,
            },
        )

        image_urls = normalize_image_urls(data.get("image_urls") or [])
        images_created = 0

        if image_urls:
            car.images.all().delete()

            for index, image_url in enumerate(image_urls):
                CarImage.objects.create(
                    car=car,
                    image_url=image_url,
                    is_main=(index == 0),
                    position=index,
                )
                images_created += 1

        return Response(
            {
                "created": created,
                "updated": not created,
                "car_id": car.id,
                "source_id": source_id,
                "images_count": len(image_urls),
                "images_created": images_created,
            },
            status=status.HTTP_201_CREATED if created else status.HTTP_200_OK,
        )