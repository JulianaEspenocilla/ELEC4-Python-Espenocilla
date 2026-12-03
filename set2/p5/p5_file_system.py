# Name: Juliana Marie D. Espenocilla
# Section: 4-BSIT C
# Activity: P5 - Student Information File System
# Date: December 2026

students = []


def load_students():
    try:
        with open("students.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")
                if len(data) == 4:
                    students.append(data)
    except FileNotFoundError:
        pass


def save_students():
    with open("students.txt", "w") as file:
        for student in students:
            file.write(",".join(student) + "\n")


def add_student():
    student_id = input("Enter Student ID: ")
    name = input("Enter Full Name: ")
    section = input("Enter Course/Section: ")

    try:
        average = float(input("Enter Average: "))
    except ValueError:
        print("Invalid average.")
        return

    students.append([student_id, name, section, str(average)])
    save_students()
    print("Student added successfully.")


def display_students():
    if not students:
        print("No records found.")
        return

    for student in students:
        print(
            f"ID: {student[0]} | Name: {student[1]} | Section: {student[2]} | Average: {student[3]}"
        )


def search_student():
    search_id = input("Enter Student ID: ")

    for student in students:
        if student[0] == search_id:
            print(
                f"ID: {student[0]} | Name: {student[1]} | Section: {student[2]} | Average: {student[3]}"
            )
            return

    print("Student not found.")


def update_student():
    search_id = input("Enter Student ID to update: ")

    for student in students:
        if student[0] == search_id:

            student[1] = input("Edit Name: ")
            student[2] = input("New Section: ")

            try:
                student[3] = input("New Average: ")
            except ValueError:
                print("Invalid average.")
                return

            save_students()
            print("Student updated.")
            return

    print("Student not found.")


load_students()

while True:
    print("\n===== STUDENT FILE SYSTEM =====")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Student")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_student()

    elif choice == "2":
        display_students()

    elif choice == "3":
        search_student()

    elif choice == "4":
        update_student()

    elif choice == "5":
        print("Program Ended")
        break

    else:
        print("Invalid choice.")