import pytest
from app.operations import CalculatorError, calculate


@pytest.mark.parametrize("a,b,expected", [(5, 2, 2.5), (9, 3, 3), (-8, 2, -4), (1, 4, 0.25)])
def test_division(a, b, expected):
    assert calculate("divide", a, b) == expected


def test_divide_by_zero():
    with pytest.raises(CalculatorError):
        calculate("divide", 1, 0)
