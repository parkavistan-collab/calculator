import logging

from fastapi import APIRouter

from app.schemas import (BatchRequest, CalculateRequest, CalculationResponse,
                         ExpressionRequest, Operands)
from app.services import history
from app.services.expression_parser import evaluate
from app.services.operations import SYMBOLS, CalculatorError, calculate

logger = logging.getLogger("calculator")
router = APIRouter(prefix="/api/v1", tags=["calculator"])


def _run(operation: str, a: float, b: float) -> CalculationResponse:
    result = calculate(operation, a, b)
    expression = f"{a:g} {SYMBOLS[operation]} {b:g}"
    history.record(operation, expression, result)
    logger.info("%s = %s", expression, result)
    return CalculationResponse(operation=operation, expression=expression, result=result)


@router.post("/calculate", response_model=CalculationResponse, summary="Single smart endpoint")
def calculate_endpoint(req: CalculateRequest):
    return _run(req.operation, req.a, req.b)


def _register(op: str) -> None:
    @router.post(f"/{op}", response_model=CalculationResponse, summary=f"{op.capitalize()} two numbers")
    def endpoint(req: Operands):
        return _run(op, req.a, req.b)


for _op in ("add", "subtract", "multiply", "divide"):
    _register(_op)


@router.post("/expression", response_model=CalculationResponse, summary="Evaluate an expression safely")
def expression_endpoint(req: ExpressionRequest):
    result = evaluate(req.expression)
    history.record("expression", req.expression, result)
    return CalculationResponse(operation="expression", expression=req.expression, result=result)


@router.post("/batch", summary="Run several calculations in one request")
def batch_endpoint(req: BatchRequest):
    results = []
    for item in req.items:
        try:
            r = _run(item.operation, item.a, item.b)
            results.append({"status": "success", **r.model_dump(exclude={"status"})})
        except CalculatorError as exc:
            results.append({"status": "error", "operation": item.operation, "message": str(exc)})
    return {"status": "success", "count": len(results), "results": results}


@router.get("/history", summary="Last 10 calculations")
def get_history():
    return {"status": "success", "history": history.get_all()}


@router.delete("/history", summary="Clear history")
def clear_history():
    history.clear()
    return {"status": "success", "message": "History cleared"}
