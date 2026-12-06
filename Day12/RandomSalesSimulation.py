# Scenario:
'''A company wants to simulate 10 days of sales (range 100–500).
Task:
●
Generate random integers using NumPy.
●
Print the array.
●
Find the average sales.'''

import numpy as np

rng = np.random.default_rng()
sales = rng.integers(100, 501, size=10)

print("Daily sales:", sales)
print(f"Average sales: {sales.mean():.2f}")

