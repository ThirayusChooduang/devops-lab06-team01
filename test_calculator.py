
import pytest
from calculator import add, subtract, times, divide, power, factorial, average, percent, maximum

def test_add():
    assert add(2, 3) == 5


def test_subtract():
    assert subtract(5, 2) == 3


def test_times():
    assert times(3, 4) == 12


def test_divide():
    assert divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError):
        divide(10, 0)


def test_power():
    assert power(2, 3) == 8

def test_factorial():
    assert factorial(5) == 120

def test_factorial_zero():
    assert factorial(0) == 1

def test_factorial_negative():
    with pytest.raises(ValueError):
        factorial(-1)

def test_average():
    assert average([2, 4, 6]) == 4

def test_average_empty():
    with pytest.raises(ValueError):
        average([])

def test_percent():
    assert percent(25, 200) == 12.5


def test_percent_zero():
    with pytest.raises(ValueError):
        percent(10, 0)

def test_maximum():
    assert maximum([2, 8, 4, 6]) == 8

def test_maximum_negative():
    assert maximum([-5, -2, -10]) == -2

def test_maximum_empty():
    with pytest.raises(ValueError):
        maximum([])