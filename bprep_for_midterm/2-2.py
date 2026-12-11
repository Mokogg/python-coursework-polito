age = int(input("Enter student age: "))
exam_score = int(input("Enter exam score: "))
engl_sertificate =input("Does dtudent have English Sertificate? (yes or no): ")

if engl_sertificate == "yes":
    engl_sertificate = True
else:
    engl_sertificate = False

if age < 18:
    print("Too young")
elif age >= 18 and exam_score >= 70 and engl_sertificate == True:
    print("Admitted")
elif age >= 18 and exam_score >= 50 and exam_score <= 69 and engl_sertificate == True:
    print("Interview required")
else:
    print("Rejected")