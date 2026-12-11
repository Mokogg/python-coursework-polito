rolls = []

import random


current_count = 1
max_count = 1

for i in range(20):
    number = random.randint(1, 6)
    rolls.append(number)

start_index = 0

for i in range(1, len(rolls)):

    if rolls[i] == rolls[i - 1]:
        current_count += 1
    else:
        current_count = 1

    if current_count > max_count:
        max_count = current_count
        start_index = i - current_count + 1


for i in range(len(rolls)):
    if start_index == i:
        print("(", end="")

    print(rolls[i], end="")

    if start_index + max_count - 1 == i:
        print(")", end="")
    print(" ", end="")

