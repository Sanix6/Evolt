from django.contrib import admin
from django.urls import path, include

from drf_spectacular.views import (
    SpectacularAPIView,
    SpectacularSwaggerView,
    SpectacularRedocView,
)
from django.contrib.sitemaps.views import sitemap
from core.sitemaps import StaticViewSitemap, CarSitemap

sitemaps = {
    "static": StaticViewSitemap,
    "cars": CarSitemap,
}

urlpatterns = [
    path("admin/", admin.site.urls),

    path("api/", include("apps.home.urls")),
    path("api/", include("apps.cars.urls")),

    path("api/schema/", SpectacularAPIView.as_view(), name="schema"),
    path(
        "api/docs/",
        SpectacularSwaggerView.as_view(url_name="schema"),
        name="swagger-ui",
    ),
    path(
        "api/redoc/",
        SpectacularRedocView.as_view(url_name="schema"),
        name="redoc",
    ),
    path(
        "sitemap.xml",
        sitemap,
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
]


