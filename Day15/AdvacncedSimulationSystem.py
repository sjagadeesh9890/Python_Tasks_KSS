# Scenario:Simulate exam results and generate reports.
'''Task:
●
Generate random marks using random
●
Store in NumPy array
●
Convert to Pandas DataFrame
●
Use OOP to represent Student
●
Use conditions + loops to assign grades
●
Save report to file
●
Handle errors using try-except
●
Use math module for statistics'''

import math
import random
from pathlib import Path

import numpy as np
import pandas as pd


class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def grade(self):
        if self.marks >= 90:
            return "A"
        if self.marks >= 75:
            return "B"
        if self.marks >= 60:
            return "C"
        if self.marks >= 50:
            return "D"
        return "F"


names = ["Asha", "Ravi", "Meera", "Kiran", "Divya"]
marks = np.array([random.randint(0, 100) for _ in names])
records = []

for name, mark in zip(names, marks):
    student = Student(name, int(mark))
    records.append({
        "Name": student.name,
        "Marks": student.marks,
        "Grade": student.grade(),
    })

df = pd.DataFrame(records)

average = math.fsum(marks) / len(marks)
variance = math.fsum((int(mark) - average) ** 2 for mark in marks) / len(marks)
std_dev = math.sqrt(variance)

print(df.to_string(index=False))
print(f"\nClass average: {average:.2f}")
print(f"Population standard deviation: {std_dev:.2f}")

report = Path("exam_report.csv")

try:
    df.to_csv(report, index=False)
    print("Report saved to", report.resolve())
except OSError as error:
    print("Could not save the report:", error)
