# Scenario:A teacher stores student names and marks in a list of tuples.
'''Task:
●
Convert data into a dictionary
●
Use a loop + condition to find students scoring above 50
●
Use math module to calcula'''

import math
from pathlib import Path

student_records = [("Asha", 78), ("Ravi", 45), ("Meera", 92), ("Kiran", 50)]
scores = dict(student_records)

above_50 = []

for name, mark in scores.items():
    if mark > 50:
        above_50.append(f"{name}: {mark}")

average = math.fsum(scores.values()) / len(scores)

report = Path("student_scores.txt")

with report.open("w", encoding="utf-8") as file:
    file.write(f"Class average: {average:.2f}\n")
    file.write("Students scoring above 50:\n")

    for line in above_50:
        file.write(line + "\n")

print("Report saved to", report.resolve())
