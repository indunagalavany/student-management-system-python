1# from student import Student

# def main():
#     student1 = Student(101, "Rahul", 20, "Python", 85)
#     student2 = Student(102, "vijay", 21, "Python", 80)
#     print(student1.display_student_info())
#     print(student2.display_student_info())

# if __name__ == "__main__":
#     main()

2# from student import Student

# students = []  # to store student objects

# def add_student():
#     try:
#         student_id = int(input("Enter Student ID: "))
#         name = input("Enter Name: ")
#         age = int(input("Enter Age: "))
#         course = input("Enter Course: ")
#         marks = int(input("Enter Marks: "))

#         student = Student(student_id, name, age, course, marks)
#         students.append(student)
#         print("✅ Student added successfully!\n")

#     except ValueError:
#         print("❌ Invalid input. Please enter correct data.\n")


# def view_students():
#     if not students:
#         print("⚠️ No students found.\n")
#         return

#     for student in students:
#         print(student.display_student_info())
#     print()


# def menu():
#     while True:
#         print("----- Student Management System -----")
#         print("1. Add Student")
#         print("2. View Students")
#         print("3. Exit")

#         choice = input("Enter your choice: ")

#         if choice == "1":
#             add_student()
#         elif choice == "2":
#             view_students()
#         elif choice == "3":
#             print("👋 Exiting program...")
#             break
#         else:
#             print("❌ Invalid choice. Try again.\n")


# if __name__ == "__main__":
#     menu()

from student import Student
from file_handler import save_students, load_students

students = load_students()  # load existing data

def find_student_by_id(student_id):
    for student in students:
        if student.student_id == student_id:
            return student
    return None


def add_student():
    try:
        student_id = int(input("Enter Student ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = int(input("Enter Marks: "))

        student = Student(student_id, name, age, course, marks)
        students.append(student)
        save_students(students)

        print("✅ Student added and saved successfully!\n")

    except ValueError:
        print("❌ Invalid input. Please enter correct data.\n")


def view_students():
    if not students:
        print("⚠️ No students found.\n")
        return

    for student in students:
        print(student.display_student_info())
    print()


def menu():
    # while True:
    #     print("----- Student Management System -----")
    #     print("1. Add Student")
    #     print("2. View Students")
    #     print("3. Update Student")
    #     print("4. Delete Student")
    #     print("5. Exit")

    #     choice = input("Enter your choice: ")

    #     if choice == "1":
    #         add_student()
    #     elif choice == "2":
    #         view_students()
    #     elif choice == "3":
    #         update_student()
    #     elif choice == "4":
    #         delete_student()
    #     elif choice == "5":
    #         print("👋 Exiting program...")
    #         break
    #     else:
    #         print("❌ Invalid choice.\n")
    while True:
        print("----- Student Management System -----")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            print("👋 Exiting program...")
            break
        else:
            print("❌ Invalid choice.\n")


def update_student():
    try:
        student_id = int(input("Enter Student ID to update: "))
        student = find_student_by_id(student_id)

        if not student:
            print("❌ Student not found.\n")
            return

        print("Leave blank to keep existing value.")

        name = input(f"Enter Name ({student.name}): ") or student.name
        age_input = input(f"Enter Age ({student.age}): ")
        age = int(age_input) if age_input else student.age
        course = input(f"Enter Course ({student.course}): ") or student.course
        marks_input = input(f"Enter Marks ({student.marks}): ")
        marks = int(marks_input) if marks_input else student.marks

        student.name = name
        student.age = age
        student.course = course
        student.marks = marks

        save_students(students)
        print("✅ Student updated successfully!\n")

    except ValueError:
        print("❌ Invalid input.\n")
def delete_student():
    try:
        student_id = int(input("Enter Student ID to delete: "))
        student = find_student_by_id(student_id)

        if not student:
            print("❌ Student not found.\n")
            return

        students.remove(student)
        save_students(students)
        print("✅ Student deleted successfully!\n")

    except ValueError:
        print("❌ Invalid input.\n")
def add_student():
    try:
        student_id = int(input("Enter Student ID: "))

        if find_student_by_id(student_id):
            print("❌ Student ID already exists.\n")
            return

        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        course = input("Enter Course: ")
        marks = int(input("Enter Marks: "))

        student = Student(student_id, name, age, course, marks)
        students.append(student)
        save_students(students)

        print("✅ Student added and saved successfully!\n")

    except ValueError:
        print("❌ Invalid input.\n")
def search_student():
    try:
        student_id = int(input("Enter Student ID to search: "))
        student = find_student_by_id(student_id)

        if student:
            print(student.display_student_info())
        else:
            print("❌ Student not found.\n")

    except ValueError:
        print("❌ Invalid input.\n")


if __name__ == "__main__":
    menu()
