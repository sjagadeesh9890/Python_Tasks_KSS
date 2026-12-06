# A system stores numbers:nums = [1, 2, 3, 4, 5, 6]
'''Task:
●
Use list comprehension to create a new list containing only even numbers.'''

nums = [1, 2, 3, 4, 5, 6]

even_numbers = [number for number in nums if number % 2 == 0]

print(even_numbers)
