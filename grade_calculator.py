PASSING_GRADE = 75
NUMBER_OF_GRADES = 3


def get_grade(prompt):
    """Ask the user for a valid grade."""
    while True:
        try:
            grade = float(input(prompt))

            if 0 <= grade <= 100:
                return grade

            print("Please enter a grade between 0 and 100.")

        except ValueError:
            print("Invalid input. Please enter a number.")


def calculate_average(grades):
    """Calculate the average of the grades."""
    return sum(grades) / len(grades)


def display_result(name, average):
    """Display the student's average and result."""
    print("\nStudent:", name)
    print(f"Average: {average:.2f}")

    if average >= PASSING_GRADE:
        print("Result: PASSED")
    else:
        print("Result: FAILED")


def main():
    """Run the grade calculator program."""
    student_name = input("Enter your name: ")

    grades = []

    for number in range(NUMBER_OF_GRADES):
        grade = get_grade(f"Enter grade {number + 1}: ")
        grades.append(grade)

    average = calculate_average(grades)

    display_result(student_name, average)


if __name__ == "__main__":
    main()