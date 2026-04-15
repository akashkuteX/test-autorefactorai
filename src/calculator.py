def divide(a, b):
    return a / b


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def get_average(numbers):
    total = 0
    for n in numbers:
        total = total + n
    return total / len(numbers)