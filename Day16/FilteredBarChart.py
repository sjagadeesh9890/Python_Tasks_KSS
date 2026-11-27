# Filtered Bar ChartScenario:
'''marks = np.array([45, 80, 60, 30, 90])
names = ["A","B","C","D","E"]
Task:
●
Convert to DataFrame
●
Filter students with marks > 50
●
Plot bar chart only for filtered students'''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

marks = np.array([45, 80, 60, 30, 90])
names = ["A", "B", "C", "D", "E"]

df = pd.DataFrame({"Student": names, "Marks": marks})
filtered = df[df["Marks"] > 50]

plt.bar(filtered["Student"], filtered["Marks"], color="seagreen")
plt.xlabel("Student")
plt.ylabel("Marks")
plt.title("Students Scoring Above 50")
plt.show()
