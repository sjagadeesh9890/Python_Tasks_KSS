# Generate random numbers:nums = np.random.randint(1, 100, 10)
'''Task:
●
Filter values that are divisible by 5
●
Return sorted result.'''

import numpy as np

rng = np.random.default_rng()
nums = rng.integers(1, 100, size=10)

multiples_of_five = nums[nums % 5 == 0]
sorted_result = np.sort(multiples_of_five)

print("Random numbers:", nums)
print("Sorted multiples of 5:", sorted_result)
