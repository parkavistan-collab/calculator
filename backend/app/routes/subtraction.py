from fastapi import APIRouter

from app.schemas import CalculationResponse, Operands
from app.services.calculation import run

router = APIRouter(prefix="/api/v1", tags=["subtraction"])


@router.post("/subtract", response_model=CalculationResponse, summary="Subtract two numbers")
def subtract_endpoint(req: Operands):
    return run("subtract", req.a, req.b)
