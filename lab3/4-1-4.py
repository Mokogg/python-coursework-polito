word = input("Go: ")

print(word[::-1])

for ch in word:
    if ch.isupper():
        print(ch, end="")
