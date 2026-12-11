phone_number = input("Provide your phone number: ")

first_numbers = "(" + phone_number[0:4] + ") "
print(first_numbers, phone_number[3:6],"-",phone_number[6:], sep="")