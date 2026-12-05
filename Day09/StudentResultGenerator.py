# A school system calculates student results differently depending on available data. Create a Result class where a method can calculate the result using either two subjects or three subjects.
class Result:
    def calculate(self, subject1, subject2, subject3=None):
        marks = [subject1, subject2]

        if subject3 is not None:
            marks.append(subject3)

        total = sum(marks)
        average = total / len(marks)
        return total, average


result = Result()

total, average = result.calculate(80, 90)
print(f"Two subjects | Total {total} | Average {average:.2f}")

total, average = result.calculate(80, 90, 70)
print(f"Three subjects | Total {total} | Average {average:.2f}")
