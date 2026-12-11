word = input("Provide your word: ")

while word != "":
    if word.isalpha() == True:
        print("Your word have only letters")

    if word.isupper() == True:
        print("Word contains only capital letters")

    if word.islower() == True:
        print("Word contains only shmal letters")

    if word.isdigit() == True:
        print("Word contains only digits")

    if word.isalnum() == True:
        print("Word contains only letters and digits")

    if word[0].isupper() == True:
        print("Word starts with an uppercase letter")

    if word.endswith(".") == True:
        print("Word ends with a period.")