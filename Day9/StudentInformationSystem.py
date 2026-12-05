# A school wants a program to store student details. Create a Student class with attributes such as name, roll number, and marks. Create objects for at least three students and display their details.
class Student:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display_details(self):
        print(f"{self.roll_number} | {self.name} | Marks {self.marks}")


students = [
    Student("Anu", 101, 89),
    Student("Ravi", 102, 76),
    Student("Meera", 103, 94),
]

for student in students:
    student.display_details()
