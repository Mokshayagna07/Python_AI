# Lists store ordered collections of items in one variable.
# They are mutable, so you can add, change, or remove values.
# Lists are useful for marks, products, and employee names.
# You access items by index and can slice ranges of values.
# This file covers creation, methods, iteration, and comprehension.

# ------------------------------------------------------------
# 1. Creating lists
# ------------------------------------------------------------
student_names = ["Aisha", "Rohan", "Meera"]
product_prices = [199, 499, 999.50]
mixed_details = ["EMP101", "Neha", 42000, True]  # different types allowed

print(student_names)
print(product_prices)
print(mixed_details)
# Expected output:
# ['Aisha', 'Rohan', 'Meera']
# [199, 499, 999.5]
# ['EMP101', 'Neha', 42000, True]

empty_cart = []  # start with an empty shopping cart
print(empty_cart)
# Expected output:
# []


# ------------------------------------------------------------
# 2. Indexing and slicing
# ------------------------------------------------------------
# Indexing starts at 0; negative indexes count from the end

marks = [72, 85, 90, 66, 88]
print(marks[0])    # first mark
print(marks[2])    # third mark
print(marks[-1])   # last mark
# Expected output:
# 72
# 90
# 88

print(marks[1:4])  # from index 1 up to (not including) 4
print(marks[:3])   # first three marks
print(marks[2:])   # from index 2 to the end
# Expected output:
# [85, 90, 66]
# [72, 85, 90]
# [90, 66, 88]


# ------------------------------------------------------------
# 3. append(), extend(), insert()
# ------------------------------------------------------------
shopping_cart = ["Notebook", "Pen"]

shopping_cart.append("Eraser")              # add one item at the end
print(shopping_cart)
# Expected output:
# ['Notebook', 'Pen', 'Eraser']

shopping_cart.extend(["Scale", "Glue"])     # add multiple items
print(shopping_cart)
# Expected output:
# ['Notebook', 'Pen', 'Eraser', 'Scale', 'Glue']

shopping_cart.insert(1, "Pencil")           # insert at index 1
print(shopping_cart)
# Expected output:
# ['Notebook', 'Pencil', 'Pen', 'Eraser', 'Scale', 'Glue']


# ------------------------------------------------------------
# 4. remove(), pop(), clear()
# ------------------------------------------------------------
employees = ["Amit", "Priya", "Karan", "Sana", "Vikram"]

employees.remove("Karan")   # remove by value
print(employees)
# Expected output:
# ['Amit', 'Priya', 'Sana', 'Vikram']

last_employee = employees.pop()  # remove and return last item
print(last_employee)
print(employees)
# Expected output:
# Vikram
# ['Amit', 'Priya', 'Sana']

second_employee = employees.pop(1)  # remove item at index 1
print(second_employee)
print(employees)
# Expected output:
# Priya
# ['Amit', 'Sana']

employees.clear()  # remove all items
print(employees)
# Expected output:
# []


# ------------------------------------------------------------
# 5. sort() and reverse()
# ------------------------------------------------------------
class_marks = [67, 90, 45, 88, 72]

class_marks.sort()       # sort ascending
print(class_marks)
# Expected output:
# [45, 67, 72, 88, 90]

class_marks.reverse()    # reverse current order
print(class_marks)
# Expected output:
# [90, 88, 72, 67, 45]

product_names = ["Mouse", "Keyboard", "Monitor", "Cable"]
product_names.sort()
print(product_names)
# Expected output:
# ['Cable', 'Keyboard', 'Monitor', 'Mouse']


# ------------------------------------------------------------
# 6. List iteration and list comprehension
# ------------------------------------------------------------
subjects = ["Math", "Science", "English"]

# Iterate with a for loop
for subject in subjects:
    print(subject)
# Expected output:
# Math
# Science
# English

# List comprehension: create a new list in one line
original_marks = [40, 55, 70, 85]
bonus_marks = [mark + 5 for mark in original_marks]
print(bonus_marks)
# Expected output:
# [45, 60, 75, 90]

# Keep only passing marks (50 or above)
passing_marks = [mark for mark in original_marks if mark >= 50]
print(passing_marks)
# Expected output:
# [55, 70, 85]
