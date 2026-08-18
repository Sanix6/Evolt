from pathlib import Path
from django.urls import reverse_lazy
from django.utils.translation import gettext_lazy as _
from django.templatetags.static import static
import os
from dotenv import load_dotenv

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(BASE_DIR / ".env")




SECRET_KEY = 'django-insecure-e$dt=rjzaufn+_h%_m5zj9rv6*vt&00q^jbx&txjxb9%cc267k'

DEBUG = False

ALLOWED_HOSTS = ["*"]



INSTALLED_APPS = [
    'unfold',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'django.contrib.sites',
    'django.contrib.sitemaps',

    'rest_framework',
    "corsheaders",
    'drf_spectacular',
    'django_extensions',

    'apps.home',
    'apps.cars'
]

MIDDLEWARE = [
    "corsheaders.middleware.CorsMiddleware",
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'core.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'core.wsgi.application'


REST_FRAMEWORK = {
    "DEFAULT_SCHEMA_CLASS": "drf_spectacular.openapi.AutoSchema",
    "DEFAULT_PAGINATION_CLASS": "rest_framework.pagination.PageNumberPagination",
    "PAGE_SIZE": 20,
}


DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.getenv("DB_NAME"),
        "USER": os.getenv("DB_USER"),
        "PASSWORD": os.getenv("DB_PASSWORD"),
        "HOST": os.getenv("DB_HOST"),
        "PORT": os.getenv("DB_PORT"),
    }
}
SITE_ID = 1
AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


CSRF_TRUSTED_ORIGINS = [
    "https://autosat.kg",
]
SECURE_PROXY_SSL_HEADER = ("HTTP_X_FORWARDED_PROTO", "https")

CORS_ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:8000",
    "http://localhost:8000",
    "https://autosat.kg",

]
CORS_ALLOW_ALL_ORIGINS = True

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True

MEDIA_URL = "/media/"
MEDIA_ROOT = BASE_DIR / "media"

STATIC_URL = "/static/"
STATICFILES_DIRS = [
    BASE_DIR / "static",
]
STATIC_ROOT = BASE_DIR / "staticfiles"

TELEGRAM_BOT_TOKEN = "8858927195:AAHzTQHuGkM_kHOIzeughIobB3epqje4obc"
TELEGRAM_CHAT_ID = "-1004374671925"

SPECTACULAR_SETTINGS = {
    "TITLE": "autosat API",
    "DESCRIPTION": "API документация проекта autosat",
    "VERSION": "1.0.0",
    "SERVE_INCLUDE_SCHEMA": False,
}


UNFOLD = {
    "SITE_TITLE": "autosat Admin",
    "SITE_HEADER": "autosat",
    "SITE_SUBHEADER": "Панель управления",

    "SITE_LOGO": {
        "light": lambda request: static("images/evolt-logo.png"),
        "dark": lambda request: static("images/evolt-logo.png"),
    },
    "SITE_SYMBOL": "electric_bolt",

    "COLORS": {
        "primary": {
            "50": "240 253 244",
            "100": "220 252 231",
            "200": "187 247 208",
            "300": "134 239 172",
            "400": "74 222 128",
            "500": "9 157 74",    
            "600": "8 140 66",
            "700": "6 120 56",
            "800": "5 100 46",
            "900": "4 80 36",
            "950": "2 50 20",
        },
    },

    "SHOW_HISTORY": True,
    "SHOW_VIEW_ON_SITE": True,

    "SIDEBAR": {
        "show_search": True,
        "show_all_applications": True,
        "navigation": [
            {
                "title": _("Основное"),
                "separator": True,
                "items": [
                    {
                        "title": _("Главная"),
                        "icon": "dashboard",
                        "link": reverse_lazy("admin:index"),
                    },
                ],
            },
            {
                "title": _("Автомобили"),
                "separator": True,
                "items": [
                    {
                        "title": _("Марки"),
                        "icon": "branding_watermark",
                        "link": reverse_lazy("admin:cars_carbrand_changelist"),
                    },
                    {
                        "title": _("Модели"),
                        "icon": "directions_car",
                        "link": reverse_lazy("admin:cars_carmodel_changelist"),
                    },
                    {
                        "title": _("Поколения"),
                        "icon": "category",
                        "link": reverse_lazy("admin:cars_cargeneration_changelist"),
                    },
                    {
                        "title": _("Автомобили"),
                        "icon": "commute",
                        "link": reverse_lazy("admin:cars_car_changelist"),
                    },
                    {
                        "title": _("Фото автомобилей"),
                        "icon": "image",
                        "link": reverse_lazy("admin:cars_carimage_changelist"),
                    },
                    {
                        "title": _("Заявки"),
                        "icon": "image",
                        "link": reverse_lazy("admin:cars_leadrequest_changelist"),
                    },

                ],
            },
            {
                "title": _("О компании"),
                "separator": True,
                "items": [
                    {
                        "title": _("Преимущества"),
                        "icon": "verified",
                        "link": reverse_lazy(
                            "admin:home_companyadvantage_changelist"
                        ),
                    },
                    {
                        "title": _("Карточки о компании"),
                        "icon": "business",
                        "link": reverse_lazy(
                            "admin:home_aboutcompanycard_changelist"
                        ),
                    },
                    {
                        "title": _("Частые вопросы"),
                        "icon": "help",
                        "link": reverse_lazy("admin:home_faq_changelist"),
                    },
                ],
            },
        ],
    },

    "STYLES": [
        lambda request: static("css/admin.css"),
    ],
}