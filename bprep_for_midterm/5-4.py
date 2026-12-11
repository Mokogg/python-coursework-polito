def first_uppercase(text):

    for i in range(len(text)):

        if text[i].isupper() == True:

            return i
    return -1



text = "helloWorld"
result = first_uppercase(text)
print(result)