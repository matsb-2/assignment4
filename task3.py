from functools import wraps


def logger(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}...")
        result = func(*args, **kwargs)
        print("Done.")
        return result
    return wrapper


def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator


def require_positive(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        for value in args:
            if not isinstance(value, (int, float)) or value <= 0:
                print(f"Error: all arguments must be positive numbers, got {args}")
                return None
        return func(*args, **kwargs)
    return wrapper


@logger
def add(a, b):
    print("sum =", a + b)


@logger
def multiply(a, b):
    print("product =", a * b)


@repeat(3)
def say_hello():
    print("Hello!")


@require_positive
def area(length, width):
    print("area =", length * width)


@logger
@repeat(2)
def greet(name):
    print("Hi", name)


print("--- logger demo ---")
add(2, 3)
multiply(4, 5)

print("\n--- repeat demo ---")
say_hello()

print("\n--- require_positive demo ---")
area(4, 5)
area(-2, 3)

print("\n--- stacked logger + repeat ---")
greet("Mats")
