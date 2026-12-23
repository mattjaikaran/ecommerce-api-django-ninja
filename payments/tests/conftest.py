"""Shared fixtures for payments tests."""

import pytest

from .factories import (
    PaidTransactionFactory,
    PaymentMethodFactory,
    PaymentTransactionFactory,
)


@pytest.fixture
def payment_method(db):  # noqa: ARG001 - pytest-django `db` fixture requested for DB access side effect
    return PaymentMethodFactory()


@pytest.fixture
def payment_transaction(db):  # noqa: ARG001 - pytest-django `db` fixture requested for DB access side effect
    return PaymentTransactionFactory()


@pytest.fixture
def paid_transaction(db):  # noqa: ARG001 - pytest-django `db` fixture requested for DB access side effect
    return PaidTransactionFactory()
