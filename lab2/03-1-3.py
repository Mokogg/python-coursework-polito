long = input("Write long one: ")
short = input("Write short: ")

if short in long:
    print("1 is true")
    print(long.find(short))
    print(long.count(short))
else:
    print("Sequence not found")