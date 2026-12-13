print("================================")
print("     STUDENT GRADE CALCULATOR")
print("================================")

name = input("Enter student name: ")

subjects = ["English", "Maths", "Physics", "Chemistry", "Computer"]
marks = []

for subject in subjects:
    while True:
        try:
            mark = float(input("Enter marks in " + subject + ": "))
            if 0 <= mark <= 100:
                marks.append(mark)
                break
            else:
                print("Enter marks between 0 and 100.")
        except ValueError:
            print("Please enter a valid number.")

total = sum(marks)
percentage = total / len(subjects)

if percentage >= 90:
    grade = "A"
elif percentage >= 80:
    grade = "B"
elif percentage >= 70:
    grade = "C"
elif percentage >= 60:
    grade = "D"
else:
    grade = "F"

print("\n========== RESULT ==========")
print("Student Name:", name)
print("Total Marks:", total, "/ 500")
print("Percentage:", percentage, "%")
print("Grade:", grade)

if all(mark >= 33 for mark in marks):
    print("Result: PASS")
else:
    print("Result: FAIL")

print("============================")
print("Thank you for using this program!")
