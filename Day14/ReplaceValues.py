# A Series:S = pd.Series([10, 50, 30, 80, 20])
'''Task:
●
Replace values greater than 40 with 0 using NumPy logic
●
Return updated Series'''


import numpy as np
import pandas as pd

series = pd.Series([10, 50, 30, 80, 20])

updated = pd.Series(np.where(series > 40, 0, series),index=series.index,)

print(updated)
