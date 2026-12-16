from pytest import mark

from scripts.calculator import add, division, multiply, substract


@mark.parametrize(
    "x, y, expected_value", [(20, 10, 10), (40, 10, 30), (70, 20, 50), (60, 40, 20)]
)
def test_substract_function(x, y, expected_value):
    assert substract(x, y) == expected_value


@mark.parametrize(
    "x, y, expected_value", [(20, 10, 30), (40, 10, 50), (70, 20, 90), (60, 40, 100)]
)
def test_addition_function(x, y, expected_value):
    assert add(x, y) == expected_value


@mark.parametrize(
    "x, y, expected_value", [(5, 2, 10), (4, 4, 16), (6, 6, 36), (7, 7, 49)]
)
def test_multiply_function(x, y, expected_value):
    assert multiply(x, y) == expected_value


@mark.parametrize(
    "x, y, expected_value", [(20, 10, 2), (40, 10, 4), (60, 20, 3), (40, 40, 1)]
)
def test_division_function(x, y, expected_value):
    assert division(x, y) == expected_value
