import sys


def squares(n):
    for i in range(1, n + 1):
        yield i * i


def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1


def read_words(text):
    for word in text.split():
        yield word


print("Squares from 1 to 5:")
for s in squares(5):
    print(s)

print("\nFirst 10 natural numbers (using next):")
gen = natural_numbers()
for _ in range(10):
    print(next(gen), end=" ")
print()

print("\nWords in sentence:")
sentence = "Generators are useful for memory efficient pipelines"
for w in read_words(sentence):
    print(w)

print("\nMemory comparison for n = 1_000_000:")
n = 1_000_000
gen_version = (i * i for i in range(n))
list_version = [i * i for i in range(n)]
print("Generator size (bytes):", sys.getsizeof(gen_version))
print("List size (bytes):     ", sys.getsizeof(list_version))
print("The generator stores only its current state, so its size is tiny.")
print("The list holds every value in memory at once, so it is millions of times larger.")
