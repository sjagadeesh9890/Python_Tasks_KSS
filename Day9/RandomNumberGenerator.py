# A program is needed to generate numbers for testing purposes. Create a generator function that produces numbers from 1 to N and prints them one by one when iterated.
def generate_numbers(n):
    for number in range(1, n + 1):
        yield number


for number in generate_numbers(5):
    print(number)
