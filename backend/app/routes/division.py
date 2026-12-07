from fastapi import APIRouter

from app.schemas import CalculationResponse, Operands
from app.services.calculation import run

router = APIRouter(prefix="/api/v1", tags=["division"])


@router.post("/divide", response_model=CalculationResponse, summary="Divide two numbers")
def divide_endpoint(req: Operands):
    return run("divide", req.a, req.b)
