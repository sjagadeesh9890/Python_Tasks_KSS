# A dataset contains:data = [[1, 2, 3], [4, 5], [6]]
'''Task:
●
Flatten the list using list comprehension.
●
Then create a new list containing squares of only even numbers.'''

data = [[1, 2, 3], [4, 5], [6]]

flattened = [number for group in data for number in group]
even_squares = [number ** 2 for number in flattened if number % 2 == 0]

print("Flattened:", flattened)
print("Even squares:", even_squares)
