from person import Person

class Student(Person):
    def __init__(self, student_id, name, age, course, marks):
        super().__init__(name, age)   # calling parent constructor
        self.student_id = student_id
        self.course = course
        self.marks = marks

    def display_student_info(self):
        return (
            f"ID: {self.student_id}, "
            f"{self.display_person_info()}, "
            f"Course: {self.course}, "
            f"Marks: {self.marks}"
        )
