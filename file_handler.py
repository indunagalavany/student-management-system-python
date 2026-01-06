from student import Student

FILE_NAME = "data.txt"

def save_students(students):
    with open(FILE_NAME, "w") as file:
        for student in students:
            file.write(
                f"{student.student_id},"
                f"{student.name},"
                f"{student.age},"
                f"{student.course},"
                f"{student.marks}\n"
            )


def load_students():
    students = []
    try:
        with open(FILE_NAME, "r") as file:
            for line in file:
                student_id, name, age, course, marks = line.strip().split(",")
                students.append(
                    Student(int(student_id), name, int(age), course, int(marks))
                )
    except FileNotFoundError:
        pass
    return students
