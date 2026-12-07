import pytest
from app.operations import calculate


@pytest.mark.parametrize("a,b,expected", [(10, 15, -5), (5, 5, 0), (0.3, 0.1, 0.2), (-2, -3, 1)])
def test_subtraction(a, b, expected):
    assert calculate("subtract", a, b) == expected
