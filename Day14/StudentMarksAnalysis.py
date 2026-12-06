# Marks data:arr = np.array([[80, 90],[70, 60],[85, 95]])
'''Task:
●
Convert into DataFrame with columns "Math"
,
"Science"
●
Add a new column Total
●
Find student with highest total'''

import numpy as np
import pandas as pd

arr = np.array([
    [80, 90],
    [70, 60],
    [85, 95],
])

df = pd.DataFrame(arr, columns=["Math", "Science"])
df.index = [1, 2, 3]
df.index.name = "Student"

df["Total"] = df["Math"] + df["Science"]

top_student = df["Total"].idxmax()

print(df)
print("Top student:", top_student)
print("Highest total:", df.loc[top_student, "Total"])
