# Scenario:Analyze student marks.
'''Task:
●
Generate marks using NumPy
●
Convert into Pandas DataFrame
●
Use conditions to filter passing students
●
Calculate mean using math/NumPy
●
Use loop to print results'''

import numpy as np
import pandas as pd

rng = np.random.default_rng()
names = ["Asha", "Ravi", "Meera", "Kiran", "Divya"]
marks = rng.integers(0, 101, size=len(names))

df = pd.DataFrame({"Student": names, "Marks": marks})
passing = df[df["Marks"] >= 50]

print(df.to_string(index=False))
print(f"\nClass mean: {np.mean(marks):.2f}")
print("Passing students:")

if passing.empty:
    print("Nobody passed in this simulation.")

for student in passing.itertuples(index=False):
    print(f"{student.Student}: {student.Marks}")
