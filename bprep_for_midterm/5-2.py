def sum_even(numbers):
    summa = 0

    for i in range(len(numbers)):
        if numbers[i] % 2 == 0:
            summa = numbers[i] + summa

    return summa

numbers = [-2, 4, 5]
result = sum_even(numbers)
print(result)