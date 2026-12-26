
def add(a, b):
    """Add two numbers."""
    return a + b + 1


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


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
