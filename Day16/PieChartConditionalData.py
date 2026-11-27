#  Pie Chart with Conditional Data Scenario:
'''scores = np.array([40, 60, 80, 30, 90])
Task:
●
Categorize into:
○
Pass (>50)
○
Fail (<=50)
●
Count using NumPy/Pandas
●
Plot pie chart for Pass vs Fail'''

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

scores = np.array([40, 60, 80, 30, 90])
df = pd.DataFrame({"Score": scores})

df["Status"] = np.where(df["Score"] > 50, "Pass(>50)", "Fail(<=50)")
count = df["Status"].value_counts()

plt.pie(count.values, labels=count.index, autopct="%1.1f%%", startangle=90)
plt.title("Pass vs Fail Distribution")
plt.show()
