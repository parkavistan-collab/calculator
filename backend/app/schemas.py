from typing import Literal

from pydantic import BaseModel, Field

Operation = Literal["add", "subtract", "multiply", "divide"]


class Operands(BaseModel):
    a: float
    b: float


class CalculateRequest(Operands):
    operation: Operation


class ExpressionRequest(BaseModel):
    expression: str = Field(min_length=1, max_length=200, examples=["(10 + 5) * 3 / 2"])


class BatchRequest(BaseModel):
    items: list[CalculateRequest] = Field(min_length=1, max_length=20)


class CalculationResponse(BaseModel):
    status: str = "success"
    operation: str
    expression: str
    result: int | float
