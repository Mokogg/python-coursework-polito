n = input("Enter number: ")
increase = 0
previous =  int(n)

while n != "":

    n = int(n)
    
    if n > previous:
        increase += 1

    previous = n

    n = input("Enter number: ")
    
print("Increases:", increase)