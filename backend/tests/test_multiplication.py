import pytest
from app.operations import calculate


@pytest.mark.parametrize("a,b,expected", [(4, 2.5, 10), (-3, -3, 9), (0, 99, 0), (0.1, 3, 0.3)])
def test_multiplication(a, b, expected):
    assert calculate("multiply", a, b) == expected
