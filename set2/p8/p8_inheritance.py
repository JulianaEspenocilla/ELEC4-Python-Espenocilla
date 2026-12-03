# Name: Juliana Marie D. Espenocilla
# Section: 4-BSIT C
# Activity: P8 - Inheritance and Polymorphism
# Date: December 2026


class Person:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"My name is {self.name} and I am {self.age} years old.")


class Student(Person):

    def __init__(self, name, age, course):
        super().__init__(name, age)
        self.course = course

    def introduce(self):
        print(
            f"I am {self.name}, {self.age} years old, and I am a student taking {self.course}."
        )


class Teacher(Person):

    def __init__(self, name, age, subject):
        super().__init__(name, age)
        self.subject = subject

    def introduce(self):
        print(
            f"I am {self.name}, {self.age} years old, and I teach {self.subject}."
        )


student1 = Student("Juliana Marie D. Espenocilla", 21, "BSIT")
student2 = Student("Maria Santos", 22, "BSIT")
teacher1 = Teacher("Mr. Carl Gustaf Patrik B. Ferrer", 30, "Python Programming")


people = [student1, student2, teacher1]

print("===== INTRODUCTIONS =====")

for person in people:
    person.introduce()


# Explanation:
# This program demonstrates inheritance because
# Student and Teacher inherit from the Person class.
# Both child classes use super() to access the parent constructor.
# Polymorphism is shown because different objects are stored
# in one list and the same introduce() method is called.
# Each class gives a different output because of method overriding.