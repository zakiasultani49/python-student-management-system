import json
import os

FILE_NAME = "students.json"


# Load students from JSON file
def load_students():
    if os.path.exists(FILE_NAME):
        try:
            with open(FILE_NAME, "r") as file:
                return json.load(file)
        except (json.JSONDecodeError, OSError):
            print("Error loading student data!")
            return []
    return []


# Save students to JSON file
def save_students(students):
    with open(FILE_NAME, "w") as file:
        json.dump(students, file, indent=4)


# Add a new student
def add_student(students):
    student_id = input("Enter Student ID: ").strip()

    if not student_id:
        print("Student ID cannot be empty!")
        return

    if any(s["id"] == student_id for s in students):
        print("Student ID already exists!")
        return

    name = input("Enter Student Name: ").strip()

    if not name:
        print("Name cannot be empty!")
        return

    try:
        age = int(input("Enter Student Age: "))

        if age <= 0:
            print("Age must be greater than zero!")
            return

    except ValueError:
        print("Please enter a valid age!")
        return

    department = input("Enter Department: ").strip()

    student = {
        "id": student_id,
        "name": name,
        "age": age,
        "department": department
    }

    students.append(student)
    save_students(students)

    print("Student added successfully!")


# View all students
def view_students(students):
    if not students:
        print("No students found.")
        return

    print("\n========== STUDENT LIST ==========")

    for student in students:
        print("-" * 35)
        print("ID:", student["id"])
        print("Name:", student["name"])
        print("Age:", student["age"])
        print("Department:", student["department"])


# Search student
def search_student(students):
    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:
            print("\nStudent Found!")
            print("-" * 30)
            print("ID:", student["id"])
            print("Name:", student["name"])
            print("Age:", student["age"])
            print("Department:", student["department"])
            return

    print("Student not found!")


# Edit student information
def edit_student(students):
    student_id = input("Enter Student ID to edit: ").strip()

    for student in students:
        if student["id"] == student_id:

            print("\nCurrent Information:")
            print(student)

            print("\nEnter new information:")
            
            name = input("New Name (press Enter to keep old): ").strip()
            age = input("New Age (press Enter to keep old): ").strip()
            department = input("New Department (press Enter to keep old): ").strip()

            if name:
                student["name"] = name

            if age:
                try:
                    new_age = int(age)

                    if new_age <= 0:
                        print("Invalid age!")
                        return

                    student["age"] = new_age

                except ValueError:
                    print("Invalid age!")
                    return

            if department:
                student["department"] = department

            save_students(students)

            print("Student updated successfully!")
            return

    print("Student not found!")


# Delete student
def delete_student(students):
    student_id = input("Enter Student ID: ").strip()

    for student in students:
        if student["id"] == student_id:

            confirm = input("Are you sure? (yes/no): ").lower()

            if confirm == "yes":
                students.remove(student)
                save_students(students)
                print("Student deleted successfully!")
            else:
                print("Deletion cancelled.")

            return

    print("Student not found!")


# Main program
def main():

    students = load_students()

    while True:

        print("\n================================")
        print("     STUDENT MANAGEMENT SYSTEM")
        print("================================")

        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Edit Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("\nChoose an option (1-6): ")

        if choice == "1":
            add_student(students)

        elif choice == "2":
            view_students(students)

        elif choice == "3":
            search_student(students)

        elif choice == "4":
            edit_student(students)

        elif choice == "5":
            delete_student(students)

        elif choice == "6":
            print("\nThank you for using Student Management System!")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
