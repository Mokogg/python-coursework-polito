first = int(input("Provide 1 number: "))
second = int(input("Provide 2 number: "))
third = int(input("Provide 3 number: "))

if first < second < third:
    print("Numbers a in increasing order")

elif first > second > third:
    print("Numbers are in decrising order")

else:
    print("Nothing")
    