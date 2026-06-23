from rest_framework import serializers

from .models import (
    CarBrand,
    CarModel,
    CarGeneration,
    Car,
    CarImage,
    LeadRequest
)


class CarBrandSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarBrand
        fields = (
            "id",
            "name",
            "logo",
            "position",
        )


class CarModelSerializer(serializers.ModelSerializer):
    brand = CarBrandSerializer(read_only=True)

    class Meta:
        model = CarModel
        fields = (
            "id",
            "brand",
            "name",
        )


class CarGenerationSerializer(serializers.ModelSerializer):
    car_model = CarModelSerializer(read_only=True)

    class Meta:
        model = CarGeneration
        fields = (
            "id",
            "car_model",
            "name",
        )


class CarImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CarImage
        fields = (
            "id",
            "image",
            "is_main",
        )


class CarListSerializer(serializers.ModelSerializer):
    brand = CarBrandSerializer(read_only=True)
    main_image = serializers.SerializerMethodField()

    class Meta:
        model = Car
        fields = (
            "id",
            "title",
            "price",
            "year",
            "mileage",
            "country",
            "condition",
            "brand",
            "main_image",
        )

    def get_main_image(self, obj):
        image = obj.images.filter(is_main=True).first()

        if not image:
            image = obj.images.first()

        if image and image.image:
            request = self.context.get("request")
            url = image.image.url

            if request:
                return request.build_absolute_uri(url)

            return url

        return None


class CarDetailSerializer(serializers.ModelSerializer):
    brand = CarBrandSerializer(read_only=True)
    model = CarModelSerializer(read_only=True)
    generation = CarGenerationSerializer(read_only=True)
    images = CarImageSerializer(many=True, read_only=True)

    class Meta:
        model = Car
        fields = (
            "id",
            "title",
            "price",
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
            "condition",
            "description",
            "brand",
            "model",
            "generation",
            "images",
        )

class LeadRequestCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = LeadRequest
        fields = (
            "id",
            "name",
            "phone",
        )