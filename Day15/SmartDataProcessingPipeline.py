# Scenario:A system processes numeric data from file.
'''Task:
●
Read numbers from a file
●
Use NumPy for calculations (mean, std)
●
Convert results to Pandas DataFrame
●
Use exception handling for bad data
●
Use a generator to stream data
●
Apply decorator to measure execution time'''

import math
from functools import wraps
from time import perf_counter

import numpy as np
import pandas as pd


def measure_time(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            print(f"Time taken: {perf_counter() - start:.4f} seconds")

    return wrapper


def read_numbers(path):
    with open(path, encoding="utf-8") as file:
        for line_number, line in enumerate(file, start=1):
            text = line.strip()

            if not text:
                continue

            try:
                number = float(text)
                if not math.isfinite(number):
                    raise ValueError("Expected a finite number.")
            except ValueError:
                print(f"Skipped invalid value on line {line_number}: {text}")
                continue

            yield number


@measure_time
def analyze_file(path):
    values = np.fromiter(read_numbers(path), dtype=float)

    if values.size == 0:
        raise ValueError("The file contains no valid numbers.")

    return pd.DataFrame({
        "Count": [values.size],
        "Mean": [values.mean()],
        "Std": [values.std()],
    })


try:
    result = analyze_file("numbers.txt")
    print(result.to_string(index=False, float_format="{:.2f}".format))
except (OSError, ValueError) as error:
    print("Could not analyze the file:", error)
