# Scenario:● Generate a 3×3 matrix of random numbers (0–50).
'''Task:
●
Filter elements greater than 25.
●
Print filtered values.'''

import numpy as np

rng = np.random.default_rng()
matrix = rng.integers(0, 51, size=(3, 3))

filtered = matrix[matrix > 25]

print("Random matrix:")
print(matrix)
print("Values above 25:", filtered)
