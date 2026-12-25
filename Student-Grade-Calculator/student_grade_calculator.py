def calculate_grade(marks):
    total = sum(marks)
    average = total / len(marks)

    if any(mark < 35 for mark in marks):
        grade = "Fail"
        status = "Failed"
    elif average >= 90:
        grade = "A"
        status = "Passed"
    elif average >= 80:
        grade = "B"
        status = "Passed"
    elif average >= 70:
        grade = "C"
        status = "Passed"
    elif average >= 60:
        grade = "D"
        status = "Passed"
    else:
        grade = "E"
        status = "Passed"

    return total, average, grade, status


def main():
    print("===== STUDENT GRADE CALCULATOR =====")
    name = input("Enter student name: ").strip()

    if not name:
        print("Student name cannot be empty.")
        return

    subjects = ["Python", "Mathematics", "English", "Science", "Computer"]
    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter {subject} marks (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Invalid marks. Enter a value from 0 to 100.")
            except ValueError:
                print("Please enter a valid number.")

    total, average, grade, status = calculate_grade(marks)

    print("\n========== RESULT ==========")
    print("Student Name:", name)
    print("Total Marks:", total, "/ 500")
    print("Average:", f"{average:.2f}%")
    print("Grade:", grade)
    print("Result:", status)
    print("============================")


if __name__ == "__main__":
    main()
