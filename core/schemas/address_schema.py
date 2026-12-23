from datetime import datetime

from ninja import Schema

from core.schemas.user_schema import (
    UserSchema,  # noqa: TC001 - Pydantic resolves 'UserSchema' forward ref at runtime
)


class AddressSchema(Schema):
    id: int
    user: "UserSchema"
    address_line_1: str
    address_line_2: str
    city: str
    state: str
    zip_code: str
    country: str
    is_default: bool
    created_at: datetime
    updated_at: datetime


class AddressCreateSchema(Schema):
    address_line_1: str
    address_line_2: str
    city: str
    state: str
    zip_code: str
    country: str
    is_default: bool
