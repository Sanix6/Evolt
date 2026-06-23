from django.urls import path

from .views import *


urlpatterns = [
    path("company-advantages/",CompanyAdvantageListAPIView.as_view(),name="company-advantages",),
    path("about-company-cards/",AboutCompanyCardListAPIView.as_view(),name="about-company-cards",),
    path("faq/",FAQListAPIView.as_view(),name="faq",),
]