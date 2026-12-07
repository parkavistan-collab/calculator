import pytest
from app.operations import calculate


@pytest.mark.parametrize("a,b,expected", [(10, 5, 15), (0.1, 0.2, 0.3), (-3, 3, 0), (1e12, 1, 1000000000001)])
def test_addition(a, b, expected):
    assert calculate("add", a, b) == expected
