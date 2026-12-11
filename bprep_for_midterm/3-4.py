n = input("Enter number:")
minimum = int(n)
maximum = int(n)

while n != "":

    n = int(n)

    if n < minimum:
        minimum = n
    print("Minimum:", minimum)

    if n > maximum:
        maximum = n
    print("Maximum:", maximum)

    n = input("Enter number:")