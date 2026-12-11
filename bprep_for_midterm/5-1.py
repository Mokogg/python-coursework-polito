def count_positive(numbers):
    quantity = 0
    for i in range(len(numbers)):
        if numbers[i] > 0:
            quantity += 1

    return quantity


numbers = [4, -2, 0, 7, -5]

result = count_positive(numbers)
print(result)