from drf_spectacular.utils import extend_schema, OpenApiParameter
from rest_framework.generics import ListAPIView, RetrieveAPIView, CreateAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .services import send_lead_to_telegram, edit_lead_telegram_message, answer_callback_query
from .models import (
    CarBrand,
    CarModel,
    CarGeneration,
    Car,
    LeadRequest
)
from .serializers import (
    CarBrandSerializer,
    CarModelSerializer,
    CarGenerationSerializer,
    CarListSerializer,
    CarDetailSerializer,
    LeadRequestCreateSerializer
)

@extend_schema(
    tags=["Автомобили"],
    summary="Список автомобилей для главной страницы",
    parameters=[
        OpenApiParameter(
            name="condition",
            description="Фильтр по состоянию: new или used",
            required=False,
            type=str,
        ),
        OpenApiParameter(
            name="brand",
            description="ID марки",
            required=False,
            type=int,
        ),
        OpenApiParameter(
            name="model",
            description="ID модели",
            required=False,
            type=int,
        ),
        OpenApiParameter(
            name="generation",
            description="ID поколения",
            required=False,
            type=int,
        ),
    ],
)
class CarListAPIView(ListAPIView):
    serializer_class = CarListSerializer

    def get_queryset(self):
        queryset = Car.objects.filter(
            is_active=True
        ).select_related(
            "brand",
            "model",
            "generation",
        ).prefetch_related(
            "images",
        ).order_by("-created_at")

        condition = self.request.query_params.get("condition")
        brand = self.request.query_params.get("brand")
        model = self.request.query_params.get("model")
        generation = self.request.query_params.get("generation")

        if condition:
            queryset = queryset.filter(condition=condition)

        if brand:
            queryset = queryset.filter(brand_id=brand)

        if model:
            queryset = queryset.filter(model_id=model)

        if generation:
            queryset = queryset.filter(generation_id=generation)

        return queryset


@extend_schema(
    tags=["Автомобили"],
    summary="Детальная информация об автомобиле",
)
class CarDetailAPIView(RetrieveAPIView):
    serializer_class = CarDetailSerializer
    lookup_field = "id"

    def get_queryset(self):
        return Car.objects.filter(
            is_active=True
        ).select_related(
            "brand",
            "model",
            "generation",
        ).prefetch_related(
            "images",
        )


@extend_schema(
    tags=["Фильтры авто"],
    summary="Список марок автомобилей",
)
class CarBrandListAPIView(ListAPIView):
    serializer_class = CarBrandSerializer

    def get_queryset(self):
        return CarBrand.objects.all().order_by("position", "name")


@extend_schema(
    tags=["Фильтры авто"],
    summary="Список моделей автомобилей",
    parameters=[
        OpenApiParameter(
            name="brand",
            description="ID марки",
            required=False,
            type=int,
        ),
    ],
)
class CarModelListAPIView(ListAPIView):
    serializer_class = CarModelSerializer

    def get_queryset(self):
        queryset = CarModel.objects.select_related(
            "brand"
        ).order_by("brand__name", "name")

        brand = self.request.query_params.get("brand")

        if brand:
            queryset = queryset.filter(brand_id=brand)

        return queryset


@extend_schema(
    tags=["Фильтры авто"],
    summary="Список поколений автомобилей",
    parameters=[
        OpenApiParameter(
            name="model",
            description="ID модели",
            required=False,
            type=int,
        ),
    ],
)
class CarGenerationListAPIView(ListAPIView):
    serializer_class = CarGenerationSerializer

    def get_queryset(self):
        queryset = CarGeneration.objects.select_related(
            "car_model",
            "car_model__brand",
        ).order_by(
            "car_model__brand__name",
            "car_model__name",
            "name",
        )

        model = self.request.query_params.get("model")

        if model:
            queryset = queryset.filter(car_model_id=model)

        return queryset
    



@extend_schema(
    tags=["Заявки"],
    summary="Создать заявку",
)
class LeadRequestCreateAPIView(CreateAPIView):
    queryset = LeadRequest.objects.all()
    serializer_class = LeadRequestCreateSerializer

    def perform_create(self, serializer):
        lead = serializer.save()
        send_lead_to_telegram(lead)


class TelegramWebhookAPIView(APIView):
    authentication_classes = []
    permission_classes = []

    def post(self, request):
        data = request.data

        callback_query = data.get("callback_query")
        if not callback_query:
            return Response({"ok": True})

        callback_query_id = callback_query.get("id")
        callback_data = callback_query.get("data")

        if not callback_data:
            return Response({"ok": True})

        if callback_data.startswith("lead_done:"):
            lead_id = callback_data.split(":")[1]

            try:
                lead = LeadRequest.objects.get(id=lead_id)
            except LeadRequest.DoesNotExist:
                if callback_query_id:
                    answer_callback_query(
                        callback_query_id,
                        text="Заявка не найдена"
                    )

                return Response(
                    {"error": "Заявка не найдена"},
                    status=status.HTTP_404_NOT_FOUND,
                )

            if lead.status == LeadRequest.STATUS_DONE:
                if callback_query_id:
                    answer_callback_query(
                        callback_query_id,
                        text="Заявка уже была обработана"
                    )

                return Response({"ok": True})

            lead.status = LeadRequest.STATUS_DONE
            lead.save(update_fields=["status"])

            edit_lead_telegram_message(lead)

            if callback_query_id:
                answer_callback_query(
                    callback_query_id,
                    text="Заявка успешно помечена как обработанная"
                )

        return Response({"ok": True})