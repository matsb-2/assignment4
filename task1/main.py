import math
import random
import os
from random import choice, shuffle

import utils
from mypackage import greet, is_positive, square, average


def roll_dice():
    return random.randint(1, 6)


print("Task 1.1 - math module")
print("sqrt(25) =", math.sqrt(25))
print("ceil(4.2) =", math.ceil(4.2))
print("pi =", math.pi)
print()

print("Task 1.2 - random dice rolls")
for i in range(5):
    print("Roll", i + 1, "->", roll_dice())
print()

print("Task 1.3 - os module")
cwd = os.getcwd()
print("Current directory:", cwd)
print("Files here:", os.listdir(cwd))
filename = "main.py"
print(filename, "exists?", os.path.exists(filename))
print()

print("Task 1.4 - from random import choice, shuffle")
colors = ["red", "green", "blue", "yellow"]
print("Random choice:", choice(colors))
shuffle(colors)
print("Shuffled list:", colors)
print()

print("Task 1.5 - utils.py module")
print(utils.greet("Mats"))
print("Is 7 positive?", utils.is_positive(7))
print("Is -3 positive?", utils.is_positive(-3))
print()

print("Task 1.6 - mypackage package")
print(greet("Mats"))
print("is_positive(10) =", is_positive(10))
print("square(6) =", square(6))
print("average([1, 2, 3, 4, 5]) =", average([1, 2, 3, 4, 5]))
