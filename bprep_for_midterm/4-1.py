numbers = [5, 5, 3, 7, 7]
quantity = 0

for i in range(len(numbers) - 1):
    if numbers[i] == numbers[i + 1]:
        quantity += 1

print(numbers)
print()
print("Equal adjacent pairs:",quantity)