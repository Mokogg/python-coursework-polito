n = int(input("Enter only positive number: "))
cum = 0

print()

for ch in range(1,n + 1):
    cum = cum + ch
    print("Number:", ch, "| Sum:", cum)

print()

print("Final summ:", cum)