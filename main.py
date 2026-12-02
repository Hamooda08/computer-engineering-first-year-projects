"""
Student Grade Manager
A beginner-friendly command-line project for managing student grades.
"""

def calculate_average(grades):
    """Return the average of a list of numeric grades."""
    if not grades:
        return 0.0
    return sum(grades) / len(grades)


def get_letter_grade(average):
    """Convert a percentage average into a letter grade."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def add_student(students):
    name = input("Student name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    raw_grades = input("Enter grades separated by commas (example: 85, 90, 78): ")
    try:
        grades = [float(value.strip()) for value in raw_grades.split(",") if value.strip()]
    except ValueError:
        print("Please enter grades as numbers.")
        return

    if not grades:
        print("Please enter at least one grade.")
        return

    if any(grade < 0 or grade > 100 for grade in grades):
        print("Grades must be between 0 and 100.")
        return

    students[name] = grades
    print(f"Added {name} successfully.")


def show_students(students):
    if not students:
        print("No students have been added yet.")
        return

    print("\n--- Student Results ---")
    for name, grades in sorted(students.items()):
        average = calculate_average(grades)
        letter = get_letter_grade(average)
        print(f"{name}: grades={grades} | average={average:.2f}% | grade={letter}")


def main():
    students = {}
    while True:
        print("\n=== Student Grade Manager ===")
        print("1. Add or update a student")
        print("2. View all student results")
        print("3. Exit")

        choice = input("Choose an option (1-3): ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            show_students(students)
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid option. Please choose 1, 2, or 3.")


if __name__ == "__main__":
    main()
