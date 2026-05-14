class Countdown:
    def __init__(self, start):
        self.current = start

    def __iter__(self):
        return self

    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        value = self.current
        self.current -= 1
        return value


class EvenNumbers:
    def __init__(self, limit):
        self.limit = limit
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current >= self.limit:
            raise StopIteration
        value = self.current
        self.current += 2
        return value


class FibonacciIterator:
    def __init__(self, n):
        self.n = n
        self.count = 0
        self.a = 0
        self.b = 1

    def __iter__(self):
        return self

    def __next__(self):
        if self.count >= self.n:
            raise StopIteration
        value = self.a
        self.a, self.b = self.b, self.a + self.b
        self.count += 1
        return value


print("Countdown from 5:")
for x in Countdown(5):
    print(x)

print("\nEven numbers under 10 (for loop):")
for n in EvenNumbers(10):
    print(n)

print("Even numbers under 10 (list):", list(EvenNumbers(10)))

print("\nFirst 8 Fibonacci numbers:")
for f in FibonacciIterator(8):
    print(f)

print("\nManual next() on Countdown(3):")
c = Countdown(3)
print(next(c))
print(next(c))
print(next(c))
try:
    print(next(c))
except StopIteration:
    print("StopIteration raised - the iterator is exhausted.")
