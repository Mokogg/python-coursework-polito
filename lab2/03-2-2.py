grade = input(" Enter a letter grade: ")

if grade[0] == "A":
    value = 4.0
if grade[0] == "B":
    value = 3.0
if grade[0] == "C":
    value = 2.0
if grade[0] == "D":
    value = 1.0
if grade == "F+" and "F-":
    print("Grade is not exist")
if grade[0] == "F":
    value = 0
if len(grade) == 2:
    if grade[1] == "+" and grade[0] != "A" and grade[0] != "F":
        value = value + 0.3
    if grade[1] == "-" and grade[0] != "F":
        value = value - 0.3


print(value)


