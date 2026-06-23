from rest_framework import serializers

from .models import *


class CompanyAdvantageSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyAdvantage
        fields = (
            "id",
            "badge",
            "title",
            "description",
        )


class AboutCompanyCardSerializer(serializers.ModelSerializer):
    class Meta:
        model = AboutCompanyCard
        fields = (
            "id",
            "title",
            "description",
            "image",
        )


class FAQSerializer(serializers.ModelSerializer):
    class Meta:
        model = FAQ
        fields = (
            "id",
            "question",
            "answer",
        )