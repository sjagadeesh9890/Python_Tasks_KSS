# Temperature Trend Line Plot Scenario:
'''Daily temperatures:
temps = np.array([28, 30, 32, 31, 29])
Task:
●
Convert into Pandas Series
●
Plot a line graph
●
Add title and grid'''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

temps = np.array([28, 30, 32, 31, 29])
temp_series = pd.Series(temps, name="Temperature")

plt.plot(temp_series.index + 1, temp_series.values, marker="o")
plt.xlabel("Day")
plt.ylabel("Temperature")
plt.title("Daily Temperature Trend")
plt.grid(True)
plt.show()
