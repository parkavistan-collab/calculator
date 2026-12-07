import pytest
from fastapi.testclient import TestClient

from app.main import app
from app.services import history
from app.services.expression_parser import evaluate
from app.services.operations import CalculatorError, calculate

client = TestClient(app)


@pytest.fixture(autouse=True)
def _clean():
    history.clear()


@pytest.mark.parametrize("op,a,b,expected", [
    ("add", 10, 5, 15), ("subtract", 10, 15, -5), ("multiply", 4, 2.5, 10),
    ("divide", 5, 2, 2.5), ("add", 0.1, 0.2, 0.3), ("multiply", -3, -3, 9),
    ("add", 1e12, 1, 1000000000001),
])
def test_operations(op, a, b, expected):
    assert calculate(op, a, b) == expected


def test_divide_by_zero():
    with pytest.raises(CalculatorError):
        calculate("divide", 1, 0)


@pytest.mark.parametrize("expr,expected", [
    ("(10 + 5) * 3 / 2", 22.5), ("-4 + 10", 6), ("2 * (3 + 4) - 1", 13), ("8 ÷ 4 × 3", 6),
])
def test_expression(expr, expected):
    assert evaluate(expr) == expected


@pytest.mark.parametrize("expr", ["__import__('os')", "2 ** 8", "abs(-1)", "1 +", "", "a + 1", "1 / 0"])
def test_expression_rejects_unsafe_or_invalid(expr):
    with pytest.raises(CalculatorError):
        evaluate(expr)


def test_api_calculate():
    r = client.post("/api/v1/calculate", json={"operation": "divide", "a": 10, "b": 4})
    assert r.status_code == 200
    assert r.json()["result"] == 2.5 and r.json()["status"] == "success"


def test_api_divide_by_zero_returns_400():
    r = client.post("/api/v1/divide", json={"a": 1, "b": 0})
    assert r.status_code == 400 and r.json()["status"] == "error"


def test_api_validation_422():
    r = client.post("/api/v1/add", json={"a": "x", "b": 1})
    assert r.status_code == 422 and r.json()["status"] == "error"


def test_api_expression_and_history():
    client.post("/api/v1/expression", json={"expression": "2 + 3 * 4"})
    client.post("/api/v1/add", json={"a": 1, "b": 2})
    h = client.get("/api/v1/history").json()["history"]
    assert len(h) == 2 and h[0]["expression"] == "1 + 2"
    assert client.delete("/api/v1/history").status_code == 200
    assert client.get("/api/v1/history").json()["history"] == []


def test_history_capped_at_10():
    for i in range(15):
        client.post("/api/v1/add", json={"a": i, "b": 1})
    assert len(client.get("/api/v1/history").json()["history"]) == 10


def test_batch_partial_failure():
    r = client.post("/api/v1/batch", json={"items": [
        {"operation": "add", "a": 1, "b": 1}, {"operation": "divide", "a": 1, "b": 0}]})
    data = r.json()
    assert data["count"] == 2
    assert data["results"][0]["result"] == 2 and data["results"][1]["status"] == "error"


def test_health():
    assert client.get("/health").json()["status"] == "ok"
