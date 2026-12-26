
def add(a, b):
     return a + b


def subtract(a, b):
    return a - b


def times(a, b):
    return a * b

def square(a):
    return times(a, a)


def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def power(a, b):
    return a ** b

def factorial(n):
    if n < 0:
        raise ValueError("n must be non-negative")

    result = 1
    for i in range(1, n + 1):
        result *= i

    return result

def average(numbers):
    if len(numbers) == 0:
        raise ValueError("numbers cannot be empty")

    return sum(numbers) / len(numbers)

def percent(part, whole):
    if whole == 0:
        raise ValueError("whole cannot be zero")

    return part / whole * 100

def maximum(numbers):
    if len(numbers) == 0:
        raise ValueError("numbers cannot be empty")

    return max(numbers)
