n = input("Enter number: ")
cum = 0
quant = 0

while n != "":
    n = int(n)
    cum = cum + n
    print("Current sum:", cum)
    quant += 1

    print()

    n = input("Enter number: ")


print("Total numbers entered:", quant)