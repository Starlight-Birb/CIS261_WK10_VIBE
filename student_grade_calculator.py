"""Manage student test scores and calculate grades."""

FILE_NAME = "student_grades.txt"


def calculate_average(test1, test2, test3):
    """Return the mean of three test scores."""
    return (test1 + test2 + test3) / 3


def calculate_grade(average):
    """Return the letter grade for an average score."""
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def load_students(filename):
    """Load student records, reporting missing files and malformed rows."""
    students = []
    try:
        with open(filename, "r", encoding="utf-8") as file:
            for line_number, line in enumerate(file, start=1):
                fields = line.rstrip("\n").split("|")
                if len(fields) != 7:
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                name, student_id = fields[:2]
                try:
                    test1, test2, test3 = map(float, fields[2:5])
                except ValueError:
                    print(f"Skipping invalid scores on line {line_number}.")
                    continue

                if not name.strip() or not student_id.strip() or any(
                    score < 0 or score > 100 for score in (test1, test2, test3)
                ):
                    print(f"Skipping invalid record on line {line_number}.")
                    continue

                average = calculate_average(test1, test2, test3)
                students.append(
                    {
                        "name": name,
                        "id": student_id,
                        "test1": test1,
                        "test2": test2,
                        "test3": test3,
                        "average": average,
                        "grade": calculate_grade(average),
                    }
                )
    except FileNotFoundError:
        print(f"No saved records found. A new {filename} file will be created.")
    except OSError as error:
        print(f"Could not load student records from {filename}: {error}")

    return students


def save_students(students, filename):
    """Save all student records in pipe-delimited format."""
    try:
        with open(filename, "w", encoding="utf-8") as file:
            for student in students:
                file.write(
                    f"{student['name']}|{student['id']}|"
                    f"{student['test1']:.2f}|{student['test2']:.2f}|"
                    f"{student['test3']:.2f}|{student['average']:.2f}|"
                    f"{student['grade']}\n"
                )
    except OSError as error:
        print(f"Could not save student records to {filename}: {error}")
        return False

    print(f"Student records saved to {filename}.")
    return True


def prompt_text(prompt, field_name):
    """Read a non-empty field that is safe for the pipe-delimited file."""
    while True:
        value = input(prompt).strip()
        if not value:
            print(f"{field_name} cannot be blank.")
        elif "|" in value:
            print(f"{field_name} cannot contain the | character.")
        else:
            return value


def prompt_score(test_number):
    """Read one test score between 0 and 100."""
    while True:
        value = input(f"Enter Test {test_number} score (0-100): ").strip()
        try:
            score = float(value)
        except ValueError:
            print("Please enter a valid number.")
            continue

        if 0 <= score <= 100:
            return score
        print("The score must be between 0 and 100.")


def add_student(students):
    """Prompt for a student and append the calculated record."""
    name = prompt_text("Enter student name: ", "Name")
    student_id = prompt_text("Enter student ID: ", "Student ID")
    test1 = prompt_score(1)
    test2 = prompt_score(2)
    test3 = prompt_score(3)
    average = calculate_average(test1, test2, test3)
    student = {
        "name": name,
        "id": student_id,
        "test1": test1,
        "test2": test2,
        "test3": test3,
        "average": average,
        "grade": calculate_grade(average),
    }
    students.append(student)
    print(f"Added {name}: average {average:.2f}, grade {student['grade']}.")


def display_students(students):
    """Display all student records in a formatted table."""
    if not students:
        print("There are no student records to display.")
        return

    name_width = max(len("Name"), *(len(student["name"]) for student in students))
    id_width = max(len("Student ID"), *(len(student["id"]) for student in students))
    header = (
        f"| {'Name':<{name_width}} | {'Student ID':<{id_width}} |"
        " Test 1 | Test 2 | Test 3 | Average | Grade |"
    )
    divider = "-" * len(header)
    print(divider)
    print(header)
    print(divider)
    for student in students:
        print(
            f"| {student['name']:<{name_width}} | "
            f"{student['id']:<{id_width}} | "
            f"{student['test1']:>6.2f} | {student['test2']:>6.2f} | "
            f"{student['test3']:>6.2f} | {student['average']:>7.2f} | "
            f"{student['grade']:>5} |"
        )
    print(divider)


def display_statistics(students):
    """Display the highest, lowest, and overall class average."""
    if not students:
        print("Class statistics are unavailable until a student is added.")
        return

    averages = [student["average"] for student in students]
    print(f"Highest average: {max(averages):.2f}")
    print(f"Lowest average:  {min(averages):.2f}")
    print(f"Class average:   {sum(averages) / len(averages):.2f}")


def search_students(students):
    """Find and display students by exact, case-insensitive name."""
    search_name = input("Enter the student name to search for: ").strip()
    matches = [
        student
        for student in students
        if student["name"].casefold() == search_name.casefold()
    ]

    if not matches:
        print(f"No student named {search_name!r} was found.")
        return
    display_students(matches)


def main():
    students = load_students(FILE_NAME)
    print("Student Grade Calculator")

    while True:
        print(
            "\n1. Add student\n"
            "2. Display all students\n"
            "3. Display class statistics\n"
            "4. Search by name\n"
            "Press ESC then Enter to save and exit."
        )
        choice = input("Select an option: ").strip()

        if choice == "\x1b":
            save_students(students, FILE_NAME)
            print("Goodbye.")
            break
        if choice == "1":
            add_student(students)
        elif choice == "2":
            display_students(students)
        elif choice == "3":
            display_statistics(students)
        elif choice == "4":
            search_students(students)
        else:
            print("Invalid option. Choose 1-4 or press ESC then Enter to exit.")


if __name__ == "__main__":
    main()
