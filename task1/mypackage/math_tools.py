def square(n):
    return n * n


def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
