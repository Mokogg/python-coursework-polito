numbers = [1, 7, 9, 3, 0, 4]

print(numbers)

tuff = numbers[-1]
for i in range(len(numbers) -2, -1, -1):
    numbers[i + 1] = numbers[i]

numbers[0] = tuff
print(numbers)