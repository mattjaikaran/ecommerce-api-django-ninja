"""API configuration module.

This module contains configuration constants and settings for the ecommerce API.
"""

from .constants import (
    ALLOWED_DOCUMENT_EXTENSIONS as ALLOWED_DOCUMENT_EXTENSIONS,
)
from .constants import (
    ALLOWED_IMAGE_EXTENSIONS as ALLOWED_IMAGE_EXTENSIONS,
)
from .constants import (
    ALLOWED_VIDEO_EXTENSIONS as ALLOWED_VIDEO_EXTENSIONS,
)
from .constants import (
    ANALYTICS_BATCH_SIZE as ANALYTICS_BATCH_SIZE,
)
from .constants import (
    ANALYTICS_FLUSH_INTERVAL as ANALYTICS_FLUSH_INTERVAL,
)
from .constants import (
    API_PREFIX as API_PREFIX,
)
from .constants import (
    API_VERSION as API_VERSION,
)
from .constants import (
    AWS_S3_TIMEOUT as AWS_S3_TIMEOUT,
)
from .constants import (
    CACHE_KEY_PREFIX as CACHE_KEY_PREFIX,
)
from .constants import (
    CACHE_TIMEOUT_DAY as CACHE_TIMEOUT_DAY,
)
from .constants import (
    CACHE_TIMEOUT_LONG as CACHE_TIMEOUT_LONG,
)
from .constants import (
    CACHE_TIMEOUT_MEDIUM as CACHE_TIMEOUT_MEDIUM,
)
from .constants import (
    CACHE_TIMEOUT_SHORT as CACHE_TIMEOUT_SHORT,
)
from .constants import (
    CONVERSION_TRACKING_COOKIE_DAYS as CONVERSION_TRACKING_COOKIE_DAYS,
)
from .constants import (
    DATE_FORMAT as DATE_FORMAT,
)
from .constants import (
    DATETIME_FORMAT as DATETIME_FORMAT,
)
from .constants import (
    DEFAULT_CURRENCY as DEFAULT_CURRENCY,
)
from .constants import (
    DEFAULT_PAGE_SIZE as DEFAULT_PAGE_SIZE,
)
from .constants import (
    DEFAULT_SHIPPING_COST as DEFAULT_SHIPPING_COST,
)
from .constants import (
    DEFAULT_TAX_RATE as DEFAULT_TAX_RATE,
)
from .constants import (
    EMAIL_TEMPLATES as EMAIL_TEMPLATES,
)
from .constants import (
    EXPRESS_SHIPPING_COST as EXPRESS_SHIPPING_COST,
)
from .constants import (
    FEATURES as FEATURES,
)
from .constants import (
    FREE_SHIPPING_THRESHOLD as FREE_SHIPPING_THRESHOLD,
)
from .constants import (
    FULFILLMENT_STATUS_CHOICES as FULFILLMENT_STATUS_CHOICES,
)
from .constants import (
    HEALTH_CHECK_SERVICES as HEALTH_CHECK_SERVICES,
)
from .constants import (
    IDEMPOTENCY_KEY_TTL_HOURS as IDEMPOTENCY_KEY_TTL_HOURS,
)
from .constants import (
    INTERNATIONAL_SHIPPING_COST as INTERNATIONAL_SHIPPING_COST,
)
from .constants import (
    JWT_EXPIRY_HOURS as JWT_EXPIRY_HOURS,
)
from .constants import (
    LOCKOUT_DURATION as LOCKOUT_DURATION,
)
from .constants import (
    LOG_LEVELS as LOG_LEVELS,
)
from .constants import (
    LOW_STOCK_THRESHOLD as LOW_STOCK_THRESHOLD,
)
from .constants import (
    LOYALTY_POINTS_PER_DOLLAR as LOYALTY_POINTS_PER_DOLLAR,
)
from .constants import (
    MAX_LOGIN_ATTEMPTS as MAX_LOGIN_ATTEMPTS,
)
from .constants import (
    MAX_PAGE_SIZE as MAX_PAGE_SIZE,
)
from .constants import (
    MAX_SEARCH_RESULTS as MAX_SEARCH_RESULTS,
)
from .constants import (
    MAX_UPLOAD_SIZE as MAX_UPLOAD_SIZE,
)
from .constants import (
    MIN_SEARCH_QUERY_LENGTH as MIN_SEARCH_QUERY_LENGTH,
)
from .constants import (
    ORDER_STATUS_CHOICES as ORDER_STATUS_CHOICES,
)
from .constants import (
    OTP_EXPIRY_MINUTES as OTP_EXPIRY_MINUTES,
)
from .constants import (
    OUT_OF_STOCK_THRESHOLD as OUT_OF_STOCK_THRESHOLD,
)
from .constants import (
    OVERNIGHT_SHIPPING_COST as OVERNIGHT_SHIPPING_COST,
)
from .constants import (
    PASSWORD_MIN_LENGTH as PASSWORD_MIN_LENGTH,
)
from .constants import (
    PAYMENT_GATEWAY_TIMEOUT as PAYMENT_GATEWAY_TIMEOUT,
)
from .constants import (
    PAYMENT_STATUS_CHOICES as PAYMENT_STATUS_CHOICES,
)
from .constants import (
    PHONE_NUMBER_MAX_LENGTH as PHONE_NUMBER_MAX_LENGTH,
)
from .constants import (
    PRODUCT_DESCRIPTION_MAX_LENGTH as PRODUCT_DESCRIPTION_MAX_LENGTH,
)
from .constants import (
    PRODUCT_NAME_MAX_LENGTH as PRODUCT_NAME_MAX_LENGTH,
)
from .constants import (
    PRODUCT_SKU_MAX_LENGTH as PRODUCT_SKU_MAX_LENGTH,
)
from .constants import (
    PRODUCT_SLUG_MAX_LENGTH as PRODUCT_SLUG_MAX_LENGTH,
)
from .constants import (
    RATE_LIMIT_BURST as RATE_LIMIT_BURST,
)
from .constants import (
    RATE_LIMIT_PER_DAY as RATE_LIMIT_PER_DAY,
)
from .constants import (
    RATE_LIMIT_PER_HOUR as RATE_LIMIT_PER_HOUR,
)
from .constants import (
    RATE_LIMIT_PER_MINUTE as RATE_LIMIT_PER_MINUTE,
)
from .constants import (
    REDIS_KEYS as REDIS_KEYS,
)
from .constants import (
    REORDER_THRESHOLD as REORDER_THRESHOLD,
)
from .constants import (
    SEARCH_RESULTS_PER_PAGE as SEARCH_RESULTS_PER_PAGE,
)
from .constants import (
    SEARCH_TIMEOUT as SEARCH_TIMEOUT,
)
from .constants import (
    SENDGRID_TIMEOUT as SENDGRID_TIMEOUT,
)
from .constants import (
    SESSION_TIMEOUT as SESSION_TIMEOUT,
)
from .constants import (
    STRIPE_WEBHOOK_TOLERANCE as STRIPE_WEBHOOK_TOLERANCE,
)
from .constants import (
    SUPPORTED_CURRENCIES as SUPPORTED_CURRENCIES,
)
from .constants import (
    TAX_EXEMPT_STATES as TAX_EXEMPT_STATES,
)
from .constants import (
    TIME_FORMAT as TIME_FORMAT,
)
from .constants import (
    USERNAME_MAX_LENGTH as USERNAME_MAX_LENGTH,
)
from .constants import (
    VAT_COUNTRIES as VAT_COUNTRIES,
)
from .error_messages import ERROR_MESSAGES, SUCCESS_MESSAGES
from .settings import (
    DynamicSettings as DynamicSettings,
)
from .settings import (
    dynamic_settings as dynamic_settings,
)
from .settings import (
    get_env_setting as get_env_setting,
)
from .settings import (
    get_setting as get_setting,
)
from .settings import (
    settings as settings,
)

__all__ = [
    "ALLOWED_DOCUMENT_EXTENSIONS",
    "ALLOWED_IMAGE_EXTENSIONS",
    "API_PREFIX",
    # Constants
    "API_VERSION",
    "CACHE_KEY_PREFIX",
    "CACHE_TIMEOUT_DAY",
    "CACHE_TIMEOUT_LONG",
    "CACHE_TIMEOUT_MEDIUM",
    "CACHE_TIMEOUT_SHORT",
    "DEFAULT_CURRENCY",
    "DEFAULT_PAGE_SIZE",
    "DEFAULT_SHIPPING_COST",
    "DEFAULT_TAX_RATE",
    "EMAIL_TEMPLATES",
    # Error and success messages
    "ERROR_MESSAGES",
    "EXPRESS_SHIPPING_COST",
    "FREE_SHIPPING_THRESHOLD",
    "FULFILLMENT_STATUS_CHOICES",
    "MAX_PAGE_SIZE",
    "MAX_UPLOAD_SIZE",
    "ORDER_STATUS_CHOICES",
    "PAYMENT_STATUS_CHOICES",
    "REDIS_KEYS",
    "SUCCESS_MESSAGES",
    "SUPPORTED_CURRENCIES",
    "TAX_EXEMPT_STATES",
]
