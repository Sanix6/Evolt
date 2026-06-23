from rest_framework.generics import ListAPIView
from drf_spectacular.utils import extend_schema

from .models import *
from .serializers import *


@extend_schema(
    tags=["О компании"],
    summary="Список преимуществ компании",
    description="Возвращает активные преимущества компании для блока 'Почему выбирают нас'.",
)
class CompanyAdvantageListAPIView(ListAPIView):
    serializer_class = CompanyAdvantageSerializer

    def get_queryset(self):
        return CompanyAdvantage.objects.all()
    


@extend_schema(
    tags=["О компании"],
    summary="Карточки раздела о компании",
    description="Возвращает активные карточки для раздела 'О компании'.",
)
class AboutCompanyCardListAPIView(ListAPIView):
    serializer_class = AboutCompanyCardSerializer

    def get_queryset(self):
        return AboutCompanyCard.objects.all()
    

@extend_schema(
    tags=["Частые вопросы"],
    summary="Список частых вопросов",
    description="Возвращает активные вопросы и ответы для раздела FAQ.",
)
class FAQListAPIView(ListAPIView):
    serializer_class = FAQSerializer

    def get_queryset(self):
        return FAQ.objects.all()