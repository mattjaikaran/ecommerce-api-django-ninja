import logging

from django.apps import apps
from django.db.models.signals import post_delete, post_save
from django.dispatch import receiver

from .versioning import VersionedCache

logger = logging.getLogger(__name__)


def register_cache_signals():
    """Register cache invalidation signals for all models."""
    for app_config in apps.get_app_configs():
        for model in app_config.get_models():
            if not model._meta.abstract:  # noqa: SLF001 - private member access required by framework/internal API
                # Register save signal
                post_save.connect(
                    invalidate_model_cache,
                    sender=model,
                    dispatch_uid=f"cache_invalidate_save_{model._meta.model_name}",  # noqa: SLF001 - private member access required by framework/internal API
                )
                # Register delete signal
                post_delete.connect(
                    invalidate_model_cache,
                    sender=model,
                    dispatch_uid=f"cache_invalidate_delete_{model._meta.model_name}",  # noqa: SLF001 - private member access required by framework/internal API
                )
                logger.info("Registered cache signals for %s", model._meta.model_name)  # noqa: SLF001 - private member access required by framework/internal API


@receiver([post_save, post_delete])
def invalidate_model_cache(sender, instance, **kwargs):  # noqa: ARG001 - Django signal receiver signature
    """Invalidate cache when a model instance is saved or deleted."""
    try:
        # Get the model namespace
        namespace = sender._meta.model_name  # noqa: SLF001 - private member access required by framework/internal API

        # Create versioned cache instance
        versioned_cache = VersionedCache(namespace)

        # Invalidate all cache for this model
        versioned_cache.invalidate_all()

        # Log the invalidation
        logger.info(
            "Invalidated cache for %s - Instance ID: %s", namespace, instance.pk
        )

        # Handle related models if needed
        handle_related_models(sender, instance)

    except Exception as e:
        logger.error("Error invalidating cache for %s: %s", sender._meta.model_name, e)  # noqa: TRY400,SLF001 - keep original log level/format; private _meta is Django API


def handle_related_models(model, _instance):
    """Invalidate cache for related models."""
    try:
        # Get all related fields
        for field in model._meta.get_fields():  # noqa: SLF001 - private member access required by framework/internal API
            # Handle forward relationships
            if hasattr(field, "related_model") and field.related_model:
                related_namespace = field.related_model._meta.model_name  # noqa: SLF001 - private member access required by framework/internal API
                versioned_cache = VersionedCache(related_namespace)
                versioned_cache.invalidate_all()
                logger.info("Invalidated related cache for %s", related_namespace)

            # Handle reverse relationships
            if hasattr(field, "remote_field") and field.remote_field:  # noqa: SIM102 - nested condition kept for readability and short-circuit order
                if hasattr(field.remote_field, "model"):
                    remote_namespace = field.remote_field.model._meta.model_name  # noqa: SLF001 - private member access required by framework/internal API
                    versioned_cache = VersionedCache(remote_namespace)
                    versioned_cache.invalidate_all()
                    logger.info(
                        "Invalidated reverse related cache for %s", remote_namespace
                    )

    except Exception as e:
        logger.error(  # noqa: TRY400 - keep original log level/format; no traceback
            "Error handling related models for %s: %s",
            model._meta.model_name,  # noqa: SLF001 - private member access required by framework/internal API
            e,
        )
