import json

def save_students():
    with open("students.json", "w") as file:
        json.dump(students, file, indent=4)

def load_students():
    try:
        with open("students.json", "r") as file:
            loaded_students = json.load(file)
            return loaded_students
    except FileNotFoundError:
        print("File not found. Starting with an empty student list.")
        return []
    except json.JSONDecodeError:
        print("Invalid JSON data. Starting with an empty student list.")
        return []

students = load_students()

def add_student():
    try:
        name = input("\nEnter student name: ")
        age = int(input("Enter student age: "))
        if age <= 0:
            print("Age must be greater than zero.")
            return
        course = input("Enter student course: ")
        student = {
            "name": name,
            "age": age,
            "course": course
        }
        students.append(student)
        save_students()
        print(f"\nStudent '{name}' was added successfully.\n")    
    except ValueError:
        print("Enter a valid age.")
        return
    print(f"Current number of registered students: {len(students)}")

def view_students():
    print("\n===== REGISTERED STUDENTS =====")

    if len(students) == 0:
        print("No students registered yet.")
        return

    for index, student in enumerate(students, start=1):
        print(f"\nStudent {index}")
        print(f"Name: {student['name']}")
        print(f"Age: {student['age']}")
        print(f"Course: {student['course']}")

def search_student():
    search_name = input("\nEnter student name to search: ")
    print("\n=====SEARCH RESULTS=====")
    for student in students:
        if student["name"].lower() == search_name.lower():
            print(f"Name: {student['name']}")
            print(f"Age: {student['age']}")
            print(f"Course: {student['course']}")
            break
    else:
        print(f"Student '{search_name}' not found.")

while True:
    print("\n===== STUDENT RECORD MANAGER =====\n")
    print("1. Add student")
    print("2. View all students")
    print("3. Search student")
    print("4. Exit\n")
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Invalid input, enter a number.\n")
        continue
    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        print("Goodbye. Closing...")
        break
    else:
        print("Invalid choice. Try again.\n")