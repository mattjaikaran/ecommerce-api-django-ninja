"""Core Celery tasks for the ecommerce application.

This module contains asynchronous tasks that can be executed by Celery workers.
"""

import logging

from celery import shared_task
from django.conf import settings
from django.contrib.sessions.models import Session
from django.core.mail import send_mail
from django.utils import timezone

logger = logging.getLogger(__name__)


@shared_task(bind=True, ignore_result=True)
def cleanup_expired_sessions(self):
    """Clean up expired sessions from the database.

    This task removes all sessions that have expired to keep the database clean.
    """
    try:
        expired_sessions = Session.objects.filter(expire_date__lt=timezone.now())
        count = expired_sessions.count()
        expired_sessions.delete()

        logger.info("Cleaned up %s expired sessions", count)
        return f"Successfully cleaned up {count} expired sessions"  # noqa: TRY300 - return inside try kept to preserve flow
    except Exception as exc:
        logger.error("Error cleaning up sessions: %s", exc)  # noqa: TRY400 - keep original log level/format; no traceback
        raise self.retry(exc=exc, countdown=60, max_retries=3)  # noqa: B904 - exception chaining left as in original code


@shared_task(bind=True)
def send_notification_email(self, recipient_email, subject, message):  # noqa: D417 - self is bound by Celery bind=True; not a documented arg
    """Send a notification email asynchronously.

    Args:
        recipient_email (str): Email address of the recipient
        subject (str): Email subject
        message (str): Email message body
    """
    try:
        send_mail(
            subject=subject,
            message=message,
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[recipient_email],
            fail_silently=False,
        )

        logger.info("Email sent successfully to %s", recipient_email)
        return f"Email sent to {recipient_email}"  # noqa: TRY300 - return inside try kept to preserve flow
    except Exception as exc:
        logger.error("Error sending email to %s: %s", recipient_email, exc)  # noqa: TRY400 - keep original log level/format; no traceback
        raise self.retry(exc=exc, countdown=60, max_retries=3)  # noqa: B904 - exception chaining left as in original code


@shared_task(bind=True)
def generate_report(self, report_type, filters=None):  # noqa: D417 - self is bound by Celery bind=True; not a documented arg
    """Generate reports asynchronously.

    Args:
        report_type (str): Type of report to generate
        filters (dict, optional): Filters to apply to the report
    """
    try:
        # This is a placeholder for report generation logic
        # You can implement specific report generation based on report_type

        logger.info("Generating %s report with filters: %s", report_type, filters)

        # Simulate report generation
        # lazy: keep lazy
        import time  # noqa: PLC0415

        time.sleep(2)  # Simulate processing time

        return f"{report_type} report generated successfully"  # noqa: TRY300 - return inside try kept to preserve flow
    except Exception as exc:
        logger.error("Error generating %s report: %s", report_type, exc)  # noqa: TRY400 - keep original log level/format; no traceback
        raise self.retry(exc=exc, countdown=60, max_retries=3)  # noqa: B904 - exception chaining left as in original code
