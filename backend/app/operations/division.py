from decimal import Decimal

from .base import CalculatorError

NAME = "divide"
SYMBOL = "÷"


def execute(a: Decimal, b: Decimal) -> Decimal:
    if b == 0:
        raise CalculatorError("Division by zero is not allowed")
    return a / b
