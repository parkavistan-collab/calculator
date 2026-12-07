"""Operation registry: add a new operation by creating a module and listing it here."""
from decimal import Decimal

from . import addition, division, multiplication, subtraction
from .base import CalculatorError, to_number

_MODULES = (addition, subtraction, multiplication, division)
OPERATIONS = {m.NAME: m.execute for m in _MODULES}
SYMBOLS = {m.NAME: m.SYMBOL for m in _MODULES}


def calculate(operation: str, a: float, b: float) -> int | float:
    func = OPERATIONS.get(operation)
    if func is None:
        raise CalculatorError(f"Unknown operation '{operation}'")
    return to_number(func(Decimal(str(a)), Decimal(str(b))))


__all__ = ["CalculatorError", "OPERATIONS", "SYMBOLS", "calculate", "to_number"]
