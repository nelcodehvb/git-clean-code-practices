
name = input("Enter your name: ")

grade1 = float(input("Enter your first grade: "))
grade2 = float(input("Enter your second grade: "))
grade3 = float(input("Enter your third grade: "))

average = (grade1 + grade2 + grade3) / 3

print("Student:", name)
print("Average:", average)

if average >= 75:
    print("Result: PASSED")
else:
    print("Result: FAILED")
