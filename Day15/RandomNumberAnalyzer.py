# Scenario:A system generates random numbers for testing.
'''Task:
●
Use random to generate 10 numbers
●
Store in a list
●
Use loop + condition to count even/odd numbers
●
Use set to remove duplicates'''

import random

numbers = [random.randint(1, 20) for _ in range(10)]

even_count = 0
odd_count = 0

for number in numbers:
    if number % 2 == 0:
        even_count += 1
    else:
        odd_count += 1

unique_numbers = sorted(set(numbers))

print("Numbers:", numbers)
print("Even count:", even_count)
print("Odd count:", odd_count)
print("Unique numbers:", unique_numbers)
