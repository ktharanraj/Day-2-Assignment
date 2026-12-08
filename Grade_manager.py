"""
name = input("Enter student name: ")

mark1 = int(input("Enter mark 1: "))
mark2 = int(input("Enter mark 2: "))
mark3 = int(input("Enter mark 3: "))

total = mark1 + mark2 + mark3
average = total / 3

print("\n--- Student Grade Report ---")
print("Name:", name)
print("Total Marks:", total)
print("Average:", average)

if average >= 90:
    print("Grade: A")
elif average >= 80:
    print("Grade: B")
elif average >= 70:
    print("Grade: C")
elif average >= 60:
    print("Grade: D")
else:
    print("Grade: F")

"""
def calculate_grade(mark):
    """Returns the letter grade based on the inclusive mark range."""
    if mark >= 90:
        return "A"
    elif mark >= 80:
        return "B"
    elif mark >= 70:
        return "C"
    elif mark >= 60:
        return "D"
    else:
        return "E"


def add_student(students):
    """Prompts for student details, validates input, and appends to the list."""
    name = input("Enter student name: ").strip()
    if not name:
        print("Error: Student name cannot be empty.")
        return

    while True:
        mark_input = input(f"Enter mark for {name} (0-100): ").strip()
        try:
            mark = float(mark_input)
            if 0 <= mark <= 100:
                grade = calculate_grade(mark)
                # Store each student as a dictionary inside a list
                students.append({"name": name, "mark": mark, "grade": grade})
                print(f"Added {name} (Mark: {mark}, Grade: {grade}).")
                break
            else:
                print("Invalid range. Please enter a mark between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a numeric value for the mark.")


def show_report(students):
    """Displays a neatly aligned table and summary statistics."""
    if not students:
        print("\nNo student records found. Please add students first.")
        return

    print("\n" + "=" * 42)
    print(f"{'Name':<22} | {'Mark':>7} | {'Grade':>6}")
    print("-" * 42)

    for student in students:
        print(
            f"{student['name']:<22} | {student['mark']:>7.1f} | {student['grade']:>6}"
        )

    print("=" * 42)

    # Calculate class statistics
    marks = [s["mark"] for s in students]
    average_mark = sum(marks) / len(marks)
    highest_mark = max(marks)
    lowest_mark = min(marks)

    print(f"Class Average : {average_mark:.2f}")
    print(f"Highest Mark  : {highest_mark:.1f}")
    print(f"Lowest Mark   : {lowest_mark:.1f}")
    print("=" * 42)


def main():
    """Main interactive menu loop."""
    # Purposeful data structure: A list of dictionaries preserves insertion order,
    # allows duplicate student names, and groups each student's fields cleanly.
    students = []

    while True:
        print("\n--- Grade Manager Menu ---")
        print("1. Add student (add)")
        print("2. Show table & stats (show)")
        print("3. Quit (quit)")

        choice = input("Choose an option: ").strip().lower()

        if choice in ("1", "add"):
            add_student(students)
        elif choice in ("2", "show"):
            show_report(students)
        elif choice in ("3", "quit"):
            print("Exiting Grade Manager. Goodbye!")
            break
        else:
            print("Invalid option. Please enter 'add', 'show', or 'quit'.")


if __name__ == "__main__":
    main()
