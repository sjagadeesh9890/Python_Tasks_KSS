# A data pipeline receives the following array:
'''[12, 7, 25, 3, 18, 10]
Scenario:
1. Convert the list into a NumPy array.
2. Sort the array.
3. Split the sorted array into two equal parts.
4. Calculate the sum of each part.
Output:
●
Sorted array
●
Two split arrays
●
Sum of each part'''

import numpy as np

data = np.array([12, 7, 25, 3, 18, 10])

sorted_data = np.sort(data)
first_part, second_part = np.split(sorted_data, 2)

print("Sorted array =", sorted_data)
print("First part   =", first_part)
print("Second part  =", second_part)
print("First sum    =", first_part.sum())
print("Second sum   =", second_part.sum())
