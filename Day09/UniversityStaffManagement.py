#  university has different staff types such as Professor, LabAssistant, and Administrator. All inherit from a base class Staff. Implement hierarchical inheritance to manage and display their information.
class Staff:
    def __init__(self, name, staff_id):
        self.name = name
        self.staff_id = staff_id

    def display_details(self):
        print(f"{self.staff_id} | {self.name} | {self.role}")


class Professor(Staff):
    role = "Professor"


class LabAssistant(Staff):
    role = "Lab Assistant"


class Administrator(Staff):
    role = "Administrator"


staff_members = [
    Professor("Dr. Rao", "S101"),
    LabAssistant("Divya", "S102"),
    Administrator("Arun", "S103"),
]

for member in staff_members:
    member.display_details()
