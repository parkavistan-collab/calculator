from fastapi import APIRouter

from app.schemas import CalculationResponse, Operands
from app.services.calculation import run

router = APIRouter(prefix="/api/v1", tags=["addition"])


@router.post("/add", response_model=CalculationResponse, summary="Add two numbers")
def add_endpoint(req: Operands):
    return run("add", req.a, req.b)
