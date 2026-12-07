import json

students = [
    {"name": "Eddie", "age": 21, "course": "Software Engineering"},
    {"name": "John", "age": 23, "course": "Computer Science"}
]

with open("students.json", "w") as file:
    json.dump(students, file)

with open("students.json", "r") as file:
    loaded_students = json.load(file)

for student in loaded_students:
    print(f"Name: {student['name']}")
    print(f"Age: {student['age']}")
    print(f"course: {student['course']}")