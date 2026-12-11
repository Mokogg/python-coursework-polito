n = int(input("Provide your number: "))
delitel = 2

while n % delitel != 0 and delitel < n:
    delitel += 1

if delitel == n:
    print("Your number is Prime")
else:
    print("Your number is not Prime")