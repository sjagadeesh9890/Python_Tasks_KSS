# Scenario:●Generate 8 random float values between 0 and 1.
'''Task:
1. Normalize by multiplying with 100
2. Filter values greater than 50
3. Sort the filtered values'''

import numpy as np

rng = np.random.default_rng()
data = rng.random(8)

scaled = data * 100
filtered = scaled[scaled > 50]
sorted_values = np.sort(filtered)

print("Original values:", data)
print("Scaled values:", scaled)
print("Values above 50:", filtered)
print("Sorted values:", sorted_values)
