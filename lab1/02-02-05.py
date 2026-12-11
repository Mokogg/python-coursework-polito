student_id1 = input("go1: ")
student_id2 = input("go2: ")

if int(student_id1[1::]) < int(student_id2[1::]):
    student_id1s = "s" + student_id1
    student_id2s = "s" + student_id2
    print(student_id1)
    print(student_id2)
else:
    print(student_id2)
    print(student_id1)