PIN = "1234"
attempt = 3
pin_is_correct = False


while attempt > 0 and not pin_is_correct:
    user = input("Write your PIN: ")


    if user == PIN:
        pin_is_correct = True
        print("Your pin is correct!")
    else:
        attempt = attempt - 1
        print("Your pin is incorrect")

if not pin_is_correct:
    print("Your bank card is blocked")
    
