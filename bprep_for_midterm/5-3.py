def count_decreases(numbers):
    opa = 0
    for i in range(len(numbers) - 1):
        if numbers[i] > numbers[i + 1]:
            opa += 1

    return opa

numbers = [8, 3, 5, 2, 2, 1]
result = count_decreases(numbers)
print(result)