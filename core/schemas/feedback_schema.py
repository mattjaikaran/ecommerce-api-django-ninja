from datetime import datetime
from uuid import UUID

from ninja import Schema

from core.schemas.user_schema import (
    UserSchema,  # noqa: TC001 - Pydantic resolves 'UserSchema' forward ref at runtime
)


class CustomerFeedbackSchema(Schema):
    id: UUID
    customer: "UserSchema"
    feedback: str
    rating: int
    created_at: datetime
    updated_at: datetime


class CustomerFeedbackCreateSchema(Schema):
    customer_id: UUID
    feedback: str
    rating: int
