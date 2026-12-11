number = int(input("Provide a number >1: "))
d = 2

while number > 1:
    if number % d == 0:
        print(d)
        number = number // d
    else:
        d += 1