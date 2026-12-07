from decimal import Decimal

NAME = "multiply"
SYMBOL = "×"


def execute(a: Decimal, b: Decimal) -> Decimal:
    return a * b
