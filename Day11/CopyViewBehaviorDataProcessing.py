# Scenario:A dataset:[10, 20, 30, 40]
'''Task:
●
Create a copy of the array.
●
Modify the original array.
●
Show that the copy does not change.
●
Repeat using view() and observe the difference.'''

import numpy as np

data = np.array([10, 20, 30, 40])

copied_data = data.copy()
data[0] = 99

print("Original after first edit =", data)
print("Copy                      =", copied_data)

viewed_data = data.view()
data[1] = 77

print("Original after second edit =", data)
print("View                       =", viewed_data)
