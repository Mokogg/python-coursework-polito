first = int(input("Enter first number: "))
second = int(input("Enter second number: "))

print()


if first == second:
     print("2 numbers are equal")

elif first > second:
    print("Greater number is:", first)
    if first % 5 == 0:
        print("Divisible by 5")
    else:
         print("Not dvisible by 5")
else:
    
    print("Greater number is:", second)
    if second % 5 == 0:
            print("Divisible by 5")
    else:
             print("Not dvisible by 5")

    


