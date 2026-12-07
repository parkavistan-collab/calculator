import logging

from app.operations import SYMBOLS, calculate
from app.schemas import CalculationResponse
from app.services import history

logger = logging.getLogger("calculator")


def run(operation: str, a: float, b: float) -> CalculationResponse:
    result = calculate(operation, a, b)
    expression = f"{a:g} {SYMBOLS[operation]} {b:g}"
    history.record(operation, expression, result)
    logger.info("%s = %s", expression, result)
    return CalculationResponse(operation=operation, expression=expression, result=result)
