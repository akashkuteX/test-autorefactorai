def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def get_average(numbers):
    if not numbers:
        raise ValueError("Cannot get average of empty list")
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)


def get_max(numbers):
    if not numbers:
        raise ValueError("Cannot get max of empty list")
    return max(numbers)