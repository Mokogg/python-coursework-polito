text = input("Provide your text: ")

print("1 is:",text.isupper())

print("Even position is: ", end=" ")
for i in range(len(text)):
    if i % 2 == 1:
        print(text[i], end=" ")
print()

