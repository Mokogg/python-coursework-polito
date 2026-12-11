aboba = []
number = input("Provide only a number: ")
total = 0

while number !="":
    aboba.append(int(number))
    number = input("Provide only a number: ")

    


for i in range(len(aboba)):
    if i % 2 == 0:
        total = total + aboba[i]
    else:
        total = total -  aboba[i]
print(aboba)
print(total)