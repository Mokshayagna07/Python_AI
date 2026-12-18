# Tuples store ordered collections of items like lists.
# Unlike lists, tuples are immutable and cannot be changed.
# Use tuples for fixed data such as coordinates or ID cards.
# They support indexing, slicing, packing, and unpacking.
# This file also shows count(), index(), and list vs tuple.

# ------------------------------------------------------------
# 1. Creating tuples
# ------------------------------------------------------------
student_record = ("STU101", "Aisha", 16)
product_info = ("USB Hub", 799, True)
single_item = ("OnlyOne",)  # trailing comma makes a one-item tuple
empty_tuple = ()

print(student_record)
print(product_info)
print(single_item)
print(empty_tuple)
# Expected output:
# ('STU101', 'Aisha', 16)
# ('USB Hub', 799, True)
# ('OnlyOne',)
# ()


# ------------------------------------------------------------
# 2. Indexing and slicing
# ------------------------------------------------------------
# Indexing starts at 0, same as lists

employee = ("EMP205", "Rohan", "HR", 38000)
print(employee[0])   # employee ID
print(employee[1])   # employee name
print(employee[-1])  # last value (salary)
# Expected output:
# EMP205
# Rohan
# 38000

marks = (78, 85, 92, 66, 88)
print(marks[1:4])  # slice from index 1 to 3
print(marks[:2])   # first two marks
print(marks[3:])   # from index 3 to end
# Expected output:
# (85, 92, 66)
# (78, 85)
# (66, 88)


# ------------------------------------------------------------
# 3. Tuple packing and unpacking
# ------------------------------------------------------------
# Packing: multiple values assigned into one tuple
shopping_item = "Notebook", 45, 2  # packed into a tuple
print(shopping_item)
# Expected output:
# ('Notebook', 45, 2)

# Unpacking: split tuple values into separate variables
item_name, item_price, item_qty = shopping_item
print(item_name)
print(item_price)
print(item_qty)
# Expected output:
# Notebook
# 45
# 2

# Real-world student unpacking
roll_no, name, grade = ("12", "Meera", "A")
print(roll_no, name, grade)
# Expected output:
# 12 Meera A


# ------------------------------------------------------------
# 4. count() and index()
# ------------------------------------------------------------
attendance = ("Present", "Absent", "Present", "Present", "Leave")

present_count = attendance.count("Present")  # how many times value appears
print(present_count)
# Expected output:
# 3

first_absent = attendance.index("Absent")    # first index of value
print(first_absent)
# Expected output:
# 1

product_codes = ("P01", "P02", "P03", "P02", "P04")
print(product_codes.count("P02"))
print(product_codes.index("P03"))
# Expected output:
# 2
# 2


# ------------------------------------------------------------
# 5. Difference between lists and tuples
# ------------------------------------------------------------
# Lists are mutable (can change); tuples are immutable (cannot change)

mutable_marks = [70, 80, 90]
mutable_marks[1] = 85          # allowed for lists
print(mutable_marks)
# Expected output:
# [70, 85, 90]

fixed_coordinates = (10, 20)
# fixed_coordinates[0] = 15    # would raise TypeError for tuples
print(fixed_coordinates)
# Expected output:
# (10, 20)

# Quick comparison example
list_example = ["Amit", "Neha"]     # use when data may change
tuple_example = ("Amit", "Neha")    # use when data should stay fixed
print(type(list_example))
print(type(tuple_example))
# Expected output:
# <class 'list'>
# <class 'tuple'>
