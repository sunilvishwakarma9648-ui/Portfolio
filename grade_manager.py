import json
import os

DATA_FILE = "students.json"


def load_students():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_students(students):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(students, file, indent=2, ensure_ascii=False)


def calculate_grade(percentage):
    if percentage >= 85:
        return "A+"
    if percentage >= 75:
        return "A"
    if percentage >= 60:
        return "B"
    if percentage >= 50:
        return "C"
    return "D"


def add_student(students):
    name = input("Student name: ").strip()
    roll_no = input("Roll number: ").strip()
    try:
        marks = [
            float(input(f"Subject {i} marks (0-100): ").strip())
            for i in range(1, 4)
        ]
    except ValueError:
        print("Invalid marks. Please enter numbers only.")
        return

    total = sum(marks)
    percentage = round(total / 3, 2)
    grade = calculate_grade(percentage)

    students.append(
        {
            "roll_no": roll_no,
            "name": name,
            "marks": marks,
            "total": total,
            "percentage": percentage,
            "grade": grade,
        }
    )
    save_students(students)
    print(f"Saved: {name} | {percentage}% | Grade {grade}")


def view_students(students):
    if not students:
        print("No student records found.")
        return

    print("\nRoll | Name | Total | % | Grade")
    print("-" * 42)
    for s in students:
        print(
            f"{s['roll_no']} | {s['name']} | {s['total']} | {s['percentage']}% | {s['grade']}"
        )


def main():
    students = load_students()
    while True:
        print("\n1. Add Student\n2. View Records\n3. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_student(students)
        elif choice == "2":
            view_students(students)
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if _name_ == "_main_":
    main()