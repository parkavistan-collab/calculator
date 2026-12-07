from fastapi import APIRouter

from app.schemas import CalculationResponse, Operands
from app.services.calculation import run

router = APIRouter(prefix="/api/v1", tags=["multiplication"])


@router.post("/multiply", response_model=CalculationResponse, summary="Multiply two numbers")
def multiply_endpoint(req: Operands):
    return run("multiply", req.a, req.b)
