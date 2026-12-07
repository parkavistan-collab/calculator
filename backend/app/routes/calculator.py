from fastapi import APIRouter

from app.operations import CalculatorError
from app.schemas import BatchRequest, CalculateRequest, CalculationResponse, ExpressionRequest
from app.services import history
from app.services.calculation import run
from app.services.expression_parser import evaluate

router = APIRouter(prefix="/api/v1", tags=["calculator"])


@router.post("/calculate", response_model=CalculationResponse, summary="Single smart endpoint")
def calculate_endpoint(req: CalculateRequest):
    return run(req.operation, req.a, req.b)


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
            r = run(item.operation, item.a, item.b)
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
