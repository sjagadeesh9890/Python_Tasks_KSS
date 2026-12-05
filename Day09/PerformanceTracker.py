# A software team wants to track how long functions take to execute. Create a decorator that measures and prints the execution time of a function.
from functools import wraps
from time import perf_counter, sleep


def measure_time(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        start = perf_counter()
        try:
            return function(*args, **kwargs)
        finally:
            elapsed = perf_counter() - start
            print(f"{function.__name__} took {elapsed:.3f} seconds")

    return wrapper


@measure_time
def sample_task():
    sleep(0.2)
    return "Task completed"


print(sample_task())
