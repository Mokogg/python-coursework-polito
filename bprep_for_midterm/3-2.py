n = int(input("Only positive numbers: "))
quantity = 0
sum = 0

print()

for i in range(1, n + 1):
    if i % 3 == 0:
        quantity += 1
        sum = sum + i
        print(i)

print()

print("Count:", quantity)

print()

print("Sum:", sum)