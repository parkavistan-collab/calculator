import logging
import os

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.operations import CalculatorError
from app.routes import addition, calculator, division, multiplication, subtraction

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")

app = FastAPI(
    title="Calculator API",
    description="Add, subtract, multiply and divide, plus a safe expression evaluator, batch mode and history.",
    version="1.0.0",
)

origins = os.getenv("CORS_ORIGINS", "http://localhost:5173,http://localhost:3000").split(",")
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_methods=["*"], allow_headers=["*"])
for module in (calculator, addition, subtraction, multiplication, division):
    app.include_router(module.router)


@app.exception_handler(CalculatorError)
async def calculator_error_handler(_: Request, exc: CalculatorError):
    return JSONResponse(status_code=400, content={"status": "error", "message": str(exc)})


@app.exception_handler(RequestValidationError)
async def validation_error_handler(_: Request, exc: RequestValidationError):
    first = exc.errors()[0]
    field = ".".join(str(p) for p in first["loc"] if p != "body")
    return JSONResponse(status_code=422, content={"status": "error", "message": f"{field}: {first['msg']}"})


@app.get("/health", tags=["system"])
def health():
    return {"status": "ok", "version": app.version}
