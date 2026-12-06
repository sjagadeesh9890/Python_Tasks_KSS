# Given data:values = np.array([10, 12, 15, 18, 100, 14, 13])
'''Task:
●
Compute the mean and standard deviation
●
Remove values that are more than 2 standard deviations from the mean'''

import numpy as np

values = np.array([10, 12, 15, 18, 100, 14, 13])

average = values.mean()
std_dev = values.std()

distance = np.abs(values - average)
cleaned = values[distance <= 2 * std_dev]

print(f"Mean: {average:.2f}")
print(f"Standard deviation: {std_dev:.2f}")
print("After removing outliers:", cleaned)
