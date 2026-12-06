# Given marks of 5 students in 3 subjects:marks = np.array([
'''[70, 80, 90],
[60, 75, 85],
[50, 65, 70],
[90, 95, 85],
[40, 55, 60]
])
Task:
●
Calculate total marks of each student.
●
Identify students whose total marks are above the class average.'''

import numpy as np

marks = np.array([
    [70, 80, 90],
    [60, 75, 85],
    [50, 65, 70],
    [90, 95, 85],
    [40, 55, 60],
])

totals = marks.sum(axis=1)
class_average = totals.mean()
above_average = totals > class_average

student_numbers = np.arange(1, len(totals) + 1)

print("Student totals:", totals)
print("Class average:", class_average)
print("Students above average:", student_numbers[above_average])
print("Their totals:", totals[above_average])
