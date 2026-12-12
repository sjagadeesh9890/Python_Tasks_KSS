# Scenario:Manage employee data.
'''Task:
●
Create a class Employee
●
Store employees in a dictionary
●
Save data to a file
●
Use exception handling for invalid salary input
●
Use loop to display all employees'''

import csv
import math
from pathlib import Path


class Employee:
    def __init__(self, employee_id, name, salary):
        self.employee_id = employee_id
        self.name = name
        self.salary = salary

    def display(self):
        print(f"{self.employee_id} | {self.name} | {self.salary:,.2f}")


employees = {}

while True:
    employee_id = input("Employee ID or 'done': ").strip()

    if employee_id.lower() == "done":
        break

    if not employee_id or employee_id in employees:
        print("Enter a new, non-empty employee ID.")
        continue

    name = input("Employee name: ").strip()

    try:
        salary = float(input("Monthly salary: "))
        if not math.isfinite(salary) or salary < 0:
            raise ValueError("Salary must be a finite, non-negative number.")
    except ValueError as error:
        print("Invalid salary:", error)
        continue

    employees[employee_id] = Employee(employee_id, name, salary)

report = Path("employees.csv")

try:
    with report.open("w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["Employee ID", "Name", "Salary"])

        for employee in employees.values():
            writer.writerow([employee.employee_id, employee.name, employee.salary])

    print("Employee file saved to", report.resolve())
except OSError as error:
    print("Could not save the employee file:", error)

for employee in employees.values():
    employee.display()
