"""Django settings for api project - Common settings.

This module contains settings that are common across all environments.
Environment-specific settings should be defined in dev.py or prod.py.
"""

import os
from datetime import timedelta
from pathlib import Path

import environ

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent.parent

# for environment variable using django-environ library
# this allows you to use the .env file to set the environment variables
# throughout the entire application
env = environ.Env(
    # Set casting and default values
    DEBUG=(bool, False),
    SECRET_KEY=(str, ""),
    ALLOWED_HOSTS=(list, []),
    DB_NAME=(str, ""),
    DB_USER=(str, ""),
    DB_PASSWORD=(str, ""),
    DB_HOST=(str, ""),
    DB_PORT=(str, ""),
    DB_URL=(str, ""),
    REDIS_URL=(str, "redis://redis:6379/0"),
    CELERY_BROKER_URL=(str, "redis://redis:6379/0"),
    CELERY_RESULT_BACKEND=(str, "redis://redis:6379/0"),
    STRIPE_SECRET_KEY=(str, ""),
    STRIPE_WEBHOOK_SECRET=(str, ""),
    STRIPE_PUBLISHABLE_KEY=(str, ""),
    SENTRY_DSN=(str, ""),
    SENTRY_ENVIRONMENT=(str, "production"),
    SENTRY_TRACES_SAMPLE_RATE=(float, 0.1),
    SENTRY_PROFILES_SAMPLE_RATE=(float, 0.1),
    OTEL_ENABLED=(bool, False),
    OTEL_EXPORTER_OTLP_ENDPOINT=(str, "http://localhost:4317"),
    OTEL_SERVICE_NAME=(str, "ecommerce-api"),
)

# Read .env file
environ.Env.read_env(os.path.join(BASE_DIR, ".env"))  # noqa: PTH118 - os path call kept; Path return type would change callers

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = env("SECRET_KEY")

FRONTEND_URL = env("FRONTEND_URL", default="http://localhost:3000")

# Application definition
INSTALLED_APPS = [
    #####
    # Django Unfold admin panel
    #####
    "unfold",  # django-unfold
    "unfold.contrib.filters",  # django-unfold-filters
    "unfold.contrib.forms",  # django-unfold-forms
    "unfold.contrib.inlines",
    "unfold.contrib.import_export",
    #####
    # Django core packages
    #####
    "django.contrib.admin",  # admin
    "django.contrib.auth",  # auth
    "django.contrib.contenttypes",  # content types
    "django.contrib.sessions",  # sessions
    "django.contrib.messages",  # messages
    "django.contrib.staticfiles",  # static files
    #####
    # django-ninja-extra libraries
    #####
    "ninja_extra",  # django-ninja-extra
    "ninja_jwt",  # django-ninja-jwt
    #####
    # user created apps
    #####
    "core",  # core app
    "products",  # products app
    "cart",  # cart app
    "orders",  # orders app
    "analytics",  # analytics app
    "payments",  # payments app
    "coupons",  # coupons app
    "outbound_webhooks",  # outbound webhooks app
    "feature_flags",  # feature flags app
    "gift_cards",  # gift cards app
    "loyalty",  # loyalty app
    "subscriptions",  # subscriptions app
    "wishlist",  # wishlist app
    #####
    # third party packages
    #####
    "corsheaders",  # django-cors-headers for cross-origin requests
    "import_export",  # django-import-export for importing and exporting data
    "django_celery_beat",  # django-celery-beat for periodic tasks
    "django_celery_results",  # django-celery-results for storing task results
]

MIDDLEWARE = [
    "api.middleware.request_id.RequestIdMiddleware",
    "django.middleware.security.SecurityMiddleware",  # security middleware
    "django.contrib.sessions.middleware.SessionMiddleware",  # session middleware
    "corsheaders.middleware.CorsMiddleware",  # django-cors-headers
    "django.middleware.common.CommonMiddleware",  # common middleware
    "django.middleware.csrf.CsrfViewMiddleware",  # csrf view middleware
    "django.contrib.auth.middleware.AuthenticationMiddleware",  # authentication middleware
    "django.contrib.messages.middleware.MessageMiddleware",  # message middleware
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "api.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",  # django templates
        "DIRS": [],  # directories
        "APP_DIRS": True,  # app directories
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",  # debug context processor
                "django.template.context_processors.request",  # request context processor
                "django.contrib.auth.context_processors.auth",  # auth context processor
                "django.contrib.messages.context_processors.messages",  # messages context processor
            ],
        },
    },
]

WSGI_APPLICATION = "api.wsgi.application"  # wsgi application

# Database
# https://docs.djangoproject.com/en/5.1/ref/settings/#databases
DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",  # postgresql database
        "NAME": env("DB_NAME"),  # database name
        "USER": env("DB_USER"),  # database user
        "PASSWORD": env("DB_PASSWORD"),  # database password
        "HOST": env("DB_HOST"),  # database host
        "PORT": env("DB_PORT"),  # database port
    }
}

# Password validation
# https://docs.djangoproject.com/en/5.1/ref/settings/#auth-password-validators
AUTH_PASSWORD_VALIDATORS = [
    {
        "NAME": "django.contrib.auth.password_validation.UserAttributeSimilarityValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.MinimumLengthValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.CommonPasswordValidator",
    },
    {
        "NAME": "django.contrib.auth.password_validation.NumericPasswordValidator",
    },
]

# Custom user model
AUTH_USER_MODEL = "core.User"

# Django Ninja JWT settings
NINJA_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(minutes=60),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=1),
    "ROTATE_REFRESH_TOKENS": False,
    "BLACKLIST_AFTER_ROTATION": True,
    "UPDATE_LAST_LOGIN": False,
    "ALGORITHM": "HS256",
    "SIGNING_KEY": SECRET_KEY,
    "VERIFYING_KEY": None,
    "AUTH_HEADER_TYPES": ("Bearer",),
    "USER_ID_FIELD": "id",
    "USER_ID_CLAIM": "user_id",
    "AUTH_TOKEN_CLASSES": ("ninja_jwt.tokens.AccessToken",),
    "TOKEN_TYPE_CLAIM": "token_type",
    "JTI_CLAIM": "jti",
    "TOKEN_USER_CLASS": "core.User",
    "SLIDING_TOKEN_REFRESH_EXP_CLAIM": "refresh_exp",
    "SLIDING_TOKEN_LIFETIME": timedelta(minutes=5),
    "SLIDING_TOKEN_REFRESH_LIFETIME": timedelta(days=1),
}

# Django Ninja Extra settings
NINJA_EXTRA = {
    "PAGINATION_CLASS": "ninja_extra.pagination.PageNumberPaginationExtra",  # included pagination
    "PAGINATION_PER_PAGE": 50,  # 50 items per page
    "INJECTOR_MODULES": [],  # injector modules
    "THROTTLE_CLASSES": [
        "ninja_extra.throttling.AnonRateThrottle",  # anonymous user throttling
        "ninja_extra.throttling.UserRateThrottle",  # authenticated user throttling
    ],
    "THROTTLE_RATES": {
        "user": "1000/day",  # 1000 requests per day for authenticated users
        "anon": "100/day",  # 100 requests per day for anonymous users
        "login": "10/min",
        "register": "5/min",
        "password_reset": "3/min",
    },
    "NUM_PROXIES": None,  # number of proxies
    "ORDERING_CLASS": "ninja_extra.ordering.Ordering",  # included ordering
    "SEARCHING_CLASS": "ninja_extra.searching.Search",  # included searching
}

# Internationalization
# https://docs.djangoproject.com/en/5.1/topics/i18n/
LANGUAGE_CODE = "en-us"  # language code
TIME_ZONE = "UTC"  # time zone
USE_I18N = True  # use i18n
USE_TZ = True  # use tz

# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.1/howto/static-files/
STATIC_URL = "static/"
STATIC_ROOT = "static/"

# Media files

# Default primary key field type
# https://docs.djangoproject.com/en/5.1/ref/settings/#default-auto-field
DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# Redis and Cache Configuration
REDIS_URL = env("REDIS_URL")

CACHES = {
    "default": {
        "BACKEND": "django_redis.cache.RedisCache",
        "LOCATION": REDIS_URL,
        "OPTIONS": {
            "CLIENT_CLASS": "django_redis.client.DefaultClient",
            "SOCKET_CONNECT_TIMEOUT": 5,
            "SOCKET_TIMEOUT": 5,
            "COMPRESSOR": "django_redis.compressors.zlib.ZlibCompressor",
            "IGNORE_EXCEPTIONS": True,
            "CONNECTION_POOL_KWARGS": {"max_connections": 100},
            "RETRY_ON_TIMEOUT": True,
            "MAX_CONNECTIONS": 1000,
            "PICKLE_VERSION": -1,
        },
        "KEY_PREFIX": "ecommerce",
    }
}

# Cache time to live in seconds
CACHE_TTL = 60 * 15  # 15 minutes

# Session backend
SESSION_ENGINE = "django.contrib.sessions.backends.cache"
SESSION_CACHE_ALIAS = "default"

# Celery Configuration
CELERY_BROKER_URL = env("CELERY_BROKER_URL")
CELERY_RESULT_BACKEND = env("CELERY_RESULT_BACKEND")

# Celery settings
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TIMEZONE = TIME_ZONE
CELERY_ENABLE_UTC = True

# Celery Beat settings
CELERY_BEAT_SCHEDULER = "django_celery_beat.schedulers:DatabaseScheduler"

# Store task results in Django database
CELERY_RESULT_BACKEND = "django-db"
CELERY_CACHE_BACKEND = "django-cache"

# Stripe
STRIPE_SECRET_KEY = env("STRIPE_SECRET_KEY")
STRIPE_WEBHOOK_SECRET = env("STRIPE_WEBHOOK_SECRET")
STRIPE_PUBLISHABLE_KEY = env("STRIPE_PUBLISHABLE_KEY")

# Task routing
CELERY_TASK_ROUTES = {
    "core.tasks.*": {"queue": "core"},
    "products.tasks.*": {"queue": "products"},
    "orders.tasks.*": {"queue": "orders"},
    "cart.tasks.*": {"queue": "cart"},
    "payments.tasks.*": {"queue": "payments"},
    "analytics.tasks.*": {"queue": "core"},
    "loyalty.tasks.*": {"queue": "loyalty"},
    "outbound_webhooks.tasks.*": {"queue": "webhooks"},
}

# Task result expires
CELERY_RESULT_EXPIRES = 3600

# Dead Letter Queue — tasks that exhaust retries land in "dead_letter"
# Workers ack after return so a crashed worker requeues the task.
CELERY_TASK_REJECT_ON_WORKER_LOST = True
CELERY_TASK_ACKS_LATE = True

CELERY_TASK_QUEUES_MAX_PRIORITY = 10

# Per-task retry limits (max_retries on the task decorator takes precedence,
# but this is the global fallback used by on_failure routing below).
CELERY_TASK_MAX_RETRIES = 3

# Route exhausted tasks to dead_letter queue via the on_failure signal
# (configured in api/celery.py signal handler — see below).
CELERY_DEAD_LETTER_QUEUE = "dead_letter"

# Logging configuration
LOGGING = {
    "version": 1,
    "disable_existing_loggers": False,
    "formatters": {
        "verbose": {
            "format": "{levelname} {asctime} {module} {process:d} {thread:d} {message}",
            "style": "{",
        },
        "simple": {
            "format": "{levelname} {request_id} {message}",
            "style": "{",
        },
        "json": {
            "()": "pythonjsonlogger.json.JsonFormatter",
            "fmt": "%(levelname)s %(asctime)s %(name)s %(module)s %(message)s",
        },
    },
    "handlers": {
        "console": {
            "level": "DEBUG",
            "class": "logging.StreamHandler",
            "formatter": "simple",
            "filters": ["request_id"],
        },
        "console_json": {
            "level": "DEBUG",
            "class": "logging.StreamHandler",
            "formatter": "json",
            "filters": ["request_id"],
        },
    },
    "filters": {
        "request_id": {
            "()": "api.middleware.request_id.RequestIdLogFilter",
        },
    },
    "loggers": {
        "django.db.backends": {
            "level": "INFO",
            "handlers": ["console"],
            "filters": ["request_id"],
            "propagate": False,
        },
        "import_export": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "core": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "core.schemas": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "core.controllers": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "celery": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "orders": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "cart": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "products": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "analytics": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "payments": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "outbound_webhooks": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "feature_flags": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "gift_cards": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "subscriptions": {
            "handlers": ["console"],
            "filters": ["request_id"],
            "level": "INFO",
            "propagate": False,
        },
        "api.decorators": {
            "filters": ["request_id"],
            "propagate": True,
        },
        "loyalty.tasks": {
            "filters": ["request_id"],
            "propagate": True,
        },
    },
    "root": {
        "filters": ["request_id"],
    },
}

if env("OTEL_ENABLED"):
    from api.otel import setup_otel

    setup_otel()
