# An IoT device records a single sensor reading = 75.
'''Task:
●
Create a 0-D NumPy array with this value.
●
Print the value and check its number of dimensions.'''

import numpy as np

reading = np.array(75)

print("Sensor value =", reading)
print("Number of dimensions =", reading.ndim)
