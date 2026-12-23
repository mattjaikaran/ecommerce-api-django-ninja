"""API utilities module.

This module provides common utility functions and helpers used across the ecommerce API.
"""

# Import cache utilities from core.cache (centralized location)
from core.cache.settings import (
    clear_cache_pattern,
    delete_cached_data,
    get_cached_data,
    set_cached_data,
)

from .currency import format_currency
from .file_utils import get_file_url, sanitize_filename, upload_file_to_storage
from .formatting import create_slug, truncate_text
from .generators import generate_order_number, generate_secure_hash, generate_unique_id
from .http import get_client_ip, is_ajax
from .math_utils import (
    calculate_discount_amount,
    calculate_shipping_cost,
    calculate_tax_amount,
    safe_divide,
)
from .pagination import paginate_queryset
from .text_processing import chunks, deep_merge_dicts
from .validation import convert_to_bool, validate_phone_number

__all__ = [
    # Math utilities
    "calculate_discount_amount",
    "calculate_shipping_cost",
    "calculate_tax_amount",
    # Text processing utilities
    "chunks",
    # Cache utilities (from core.cache)
    "clear_cache_pattern",
    # Validation utilities
    "convert_to_bool",
    # Formatting utilities
    "create_slug",
    "deep_merge_dicts",
    "delete_cached_data",
    # Currency utilities
    "format_currency",
    # Generator utilities
    "generate_order_number",
    "generate_secure_hash",
    "generate_unique_id",
    "get_cached_data",
    # HTTP utilities
    "get_client_ip",
    # File utilities
    "get_file_url",
    "is_ajax",
    # Pagination utilities
    "paginate_queryset",
    "safe_divide",
    "sanitize_filename",
    "set_cached_data",
    "truncate_text",
    "upload_file_to_storage",
    "validate_phone_number",
]
