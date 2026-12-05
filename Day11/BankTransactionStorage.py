# A bank stores the transaction amounts of a customer in a list:
'''[1200, 500, 800, 1500]
Scenario:
●
Convert the list into a NumPy array.
●
Print the type of the object.
●
Verify that it is a NumPy ndarray.'''

import numpy as np

transactions = np.array([1200, 500, 800, 1500])

print(transactions)
print(type(transactions))
print(isinstance(transactions, np.ndarray))
