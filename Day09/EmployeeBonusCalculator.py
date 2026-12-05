# A company wants to apply a bonus calculation automatically before displaying the salary. Create an Employee class and use a decorator that modifies the salary by adding a bonus before displaying it.
from functools import wraps


def apply_bonus(rate):
    def decorator(method):
        @wraps(method)
        def wrapper(self):
            adjusted_salary = self.salary * (1 + rate)
            return method(self, adjusted_salary)

        return wrapper

    return decorator


class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    @apply_bonus(0.10)
    def display_salary(self, adjusted_salary):
        print(f"{self.name} | Salary with bonus {adjusted_salary:,.2f}")


employee = Employee("Asha", 50000)
employee.display_salary()
