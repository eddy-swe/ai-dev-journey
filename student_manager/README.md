# Student Record Manager

Practical project · **Beginner/intermediate**

We're going to build a **command-line** application that manages student records.

[Creating a Student Management System Using OOP | Medium](https://medium.com/%40skking5006j/creating-a-student-management-system-using-oop-a15f4ea3a197?utm_source=chatgpt.com)

### **What the application should do**

1. Add a new student.
2. View all registered students.
3. Search for a student by name.
4. Exit the application.
5. Save student records in a file so they remain available after closing the program.

### **Concepts we'll use**

| Feature                 | Python concept             |
| ----------------------- | -------------------------- |
| Menu                    | Variables and input        |
| Navigation              | Loops and conditionals     |
| Add student             | Functions and dictionaries |
| Store multiple students | Lists                      |
| Save records            | File handling              |
| Retrieve records        | Reading files              |
| Invalid input           | Exception handling         |

No classes or external libraries yet.

## Recommended improvements

#### Improvement 1: Validate student details
Currently, someone can enter:
- An empty name.
- An empty course.
- An age of -5.
- An age of 0.

Your program accepts these values.

Eventually, we should validate that:
- Name isn't empty.
- Course isn't empty.
- Age is a positive number.

#### Improvement 2: Your search stops at the first match
You currently have: `break`

This is perfectly fine if student names are unique.

However, imagine two students named John. Your search displays only the first John it finds, we can improve this to display every matching student.

#### Improvement 3: Protect corrupted records
Your JSONDecodeError handler returns an empty list.

That keeps the program running, but there's a potential problem: if you subsequently add a student, `save_students()` will overwrite the existing JSON file.

If that file contained important records, they could be lost.

A more robust application would preserve the damaged file and alert the user instead of silently continuing with empty records.

## Next steps:

1. **Update student**: Change a student's name, age, or course.
2. **Delete student**: Remove a student from the records.
3. **Input validation**: Prevent empty names, invalid ages, and other incorrect entries.
These will give you more practice with lists, dictionaries, functions, loops, and conditions.