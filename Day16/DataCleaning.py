# ata Cleaning + Visualization Scenario:
'''data = np.array([100, np.nan, 200, 150, np.nan, 300])
Task:
1. Convert to Pandas Series
2. Replace NaN with mean
3. Plot:
○
Line graph of cleaned data
○
Bar chart of values > average'''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

data = np.array([100, np.nan, 200, 150, np.nan, 300])

s = pd.Series(data)

mean_val = s.mean()
cleaned_s = s.fillna(mean_val)

plt.figure(figsize=(6,3))
plt.plot(cleaned_s.index,cleaned_s.values,marker ="o")
plt.xlabel("Index")
plt.ylabel("Value")
plt.title("Cleaned Data  Line Graph")
plt.grid(True)
plt.show()

above_avg = cleaned_s[cleaned_s>mean_val]
plt.figure(figsize=(6,3))
plt.bar(above_avg.index.astype(str),above_avg.values)
plt.xlabel("Index")
plt.ylabel("Value")
plt.title(f"Values > Average ({mean_val:.2f})")
plt.show()
