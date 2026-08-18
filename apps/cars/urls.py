from django.urls import path
from apps.cars.parser_api import ParserCarImportView
from .views import (
    CarListAPIView,
    CarDetailAPIView,
    CarBrandListAPIView,
    CarModelListAPIView,
    CarGenerationListAPIView,
    LeadRequestCreateAPIView,
    TelegramWebhookAPIView
)


urlpatterns = [
    path("cars/", CarListAPIView.as_view(), name="cars"),
    path("cars/<int:id>/", CarDetailAPIView.as_view(), name="car-detail"),

    path("car-brands/", CarBrandListAPIView.as_view(), name="car-brands"),
    path("car-models/", CarModelListAPIView.as_view(), name="car-models"),
    path("car-generations/", CarGenerationListAPIView.as_view(), name="car-generations"),
    path("lead-requests/",LeadRequestCreateAPIView.as_view(),name="lead-requests",),
    path("telegram/webhook/",TelegramWebhookAPIView.as_view(),name="telegram-webhook",),
    path("parser/cars/import/", ParserCarImportView.as_view()),
]