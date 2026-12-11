number = input("Provide only number: ")
total = 0
odd = 0
even = 0
if number != "":
    minimum = int(number)
    maximum = int(number)


while number != "":
    number = int(number)
    total = number + total
    print("Summ is:",total)

    if minimum > number:
        minimum = number

    if maximum < number:
        maximum = number


    if number % 2 == 0:
        even = even + 1

    if number % 2 == 1:
        odd = odd + 1

    print("Quantity of even numbers is:", even)
    print("Quantity of odd numbers is:", odd)
    print("Maximum number is:",maximum)
    print("Minimum number is:", minimum)

    number = input("Provide only number: ")

    