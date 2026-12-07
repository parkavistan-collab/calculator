from decimal import Decimal

NAME = "subtract"
SYMBOL = "-"


def execute(a: Decimal, b: Decimal) -> Decimal:
    return a - b
