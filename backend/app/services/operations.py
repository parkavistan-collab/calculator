"""Core arithmetic. Uses Decimal so 0.1 + 0.2 == 0.3 (no float drift)."""
from decimal import Decimal


class CalculatorError(ValueError):
    """Raised for any user-facing calculation problem."""


def add(a: Decimal, b: Decimal) -> Decimal:
    return a + b


def subtract(a: Decimal, b: Decimal) -> Decimal:
    return a - b


def multiply(a: Decimal, b: Decimal) -> Decimal:
    return a * b


def divide(a: Decimal, b: Decimal) -> Decimal:
    if b == 0:
        raise CalculatorError("Division by zero is not allowed")
    return a / b


OPERATIONS = {"add": add, "subtract": subtract, "multiply": multiply, "divide": divide}
SYMBOLS = {"add": "+", "subtract": "-", "multiply": "×", "divide": "÷"}


def to_number(value: Decimal) -> int | float:
    """Return int for whole results, else a float rounded to 10 places."""
    if value == value.to_integral_value():
        return int(value)
    return float(round(value, 10).normalize())


def calculate(operation: str, a: float, b: float) -> int | float:
    func = OPERATIONS.get(operation)
    if func is None:
        raise CalculatorError(f"Unknown operation '{operation}'")
    return to_number(func(Decimal(str(a)), Decimal(str(b))))
