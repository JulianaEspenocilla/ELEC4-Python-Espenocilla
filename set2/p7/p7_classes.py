# Name: Juliana Marie D. Espenocilla
# Section: 4-BSIT C
# Activity: P7 - Classes and Objects
# Date: December 2026


class Student:

    def __init__(self, student_id, name, grade):
        self.student_id = student_id
        self.name = name
        self.__grade = grade

    def display(self):
        print(
            f"ID: {self.student_id} | Name: {self.name} | Grade: {self.__grade}"
        )

    def get_grade(self):
        return self.__grade

    def update_grade(self, new_grade):

        if 0 <= new_grade <= 100:
            self.__grade = new_grade
        else:
            print("Invalid grade.")


class Subject:

    def __init__(self, subject_name):
        self.subject_name = subject_name

    def display_subject(self):
        print("Subject:", self.subject_name)


class Section:

    def __init__(self, section_name):
        self.section_name = section_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def display_students(self):

        print("\nSection:", self.section_name)

        for student in self.students:
            student.display()


subject1 = Subject("Python Programming")

student1 = Student("23-LN-0001", "Juliana Marie D. Espenocilla", 90)
student2 = Student("23-LN-0002", "Maria Santos", 88)
student3 = Student("23-LN-0003", "Pedro Reyes", 85)

student2.update_grade(92)

section1 = Section("BSIT 4-C")

section1.add_student(student1)
section1.add_student(student2)
section1.add_student(student3)

subject1.display_subject()
section1.display_students()