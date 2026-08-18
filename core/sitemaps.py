from django.contrib.sitemaps import Sitemap
from django.urls import reverse

from apps.cars.models import Car


class StaticViewSitemap(Sitemap):
    protocol = "https"
    changefreq = "weekly"
    priority = 0.9

    def items(self):
        return [
            "home",
            "catalog",
            "faq",
            "contacts",
            "warranty",
        ]

    def location(self, item):
        pages = {
            "home": "/",
            "catalog": "/catalog",
            "faq": "/faq",
            "contacts": "/contacts",
            "warranty": "/warranty",
        }
        return pages[item]


class CarSitemap(Sitemap):
    protocol = "https"
    changefreq = "daily"
    priority = 0.8

    def items(self):
        return Car.objects.filter(is_active=True)

    def lastmod(self, obj):
        return obj.created_at

    def location(self, obj):
        return f"/car/{obj.id}"