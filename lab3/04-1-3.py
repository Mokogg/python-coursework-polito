n = int(input("Provide number: "))

for i in range(0, n):
    print("*" * n)

print()

for i in range(1, n + 1):
    print(" " * (n - i) + "*" * (i * 2 - 1))

for i in range(n - 1, 0, -1):
    print(" " * (n - i) + "*" * (i * 2 - 1))