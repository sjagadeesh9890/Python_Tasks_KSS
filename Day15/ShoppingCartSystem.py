# Scenario: A user adds items to a shopping cart.
'''Task:
●
Store items in a list
●
Convert to set to remove duplicates
●
Use loop + condition to calculate total cost
●
Handle invalid input using try-except'''

prices = {"pen": 10, "book": 80, "pencil": 5}
cart = []

print("Available items: pen, book, pencil")

while True:
    item = input("Enter an item or 'done': ").strip().lower()

    if item == "done":
        break

    try:
        if item not in prices:
            raise ValueError("Choose pen, book, or pencil.")
        cart.append(item)
    except ValueError as error:
        print(error)

unique_items = set(cart)
total = 0

for item in sorted(prices):
    if item in unique_items:
        total += prices[item]

print("Unique items:", sorted(unique_items))
print("Total cost:", total)
