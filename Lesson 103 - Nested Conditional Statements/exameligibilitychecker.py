medical_cause = input("Do you have a medical cause? Y or N: ")

attendance = int(input("enter the attendance of the student:"))

if medical_cause == "Y":
    print("You are allowed to sit in the exam")
else:
    if attendance >= 75:
        print("You are allowed to sit in the exam")
    else:
        print("You are not allowed to sit in the exam")