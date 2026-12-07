"""Shared helpers for all operation modules."""
from decimal import Decimal


class CalculatorError(ValueError):
    """Raised for any user-facing calculation problem."""


def to_number(value: Decimal) -> int | float:
    """Return int for whole results, else a float rounded to 10 places."""
    if value == value.to_integral_value():
        return int(value)
    return float(round(value, 10).normalize())
