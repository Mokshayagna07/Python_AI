# Sets store unordered collections of unique items.
# They automatically remove duplicate values.
# Sets are useful for tags, unique IDs, and comparisons.
# You can add, remove, and combine sets with set operations.
# This file covers creation, updates, math ops, and membership.

# ------------------------------------------------------------
# 1. Creating sets
# ------------------------------------------------------------
# Use curly braces {} or the set() function

student_ids = {101, 102, 103, 104}
product_tags = set(["sale", "new", "gift"])
empty_set = set()  # use set(), because {} creates an empty dictionary

print(student_ids)
print(product_tags)
print(empty_set)
# Expected output:
# {101, 102, 103, 104}
# {'sale', 'new', 'gift'}   # order may vary
# set()


# ------------------------------------------------------------
# 2. Adding and removing elements
# ------------------------------------------------------------
employees = {"Amit", "Priya", "Karan"}

employees.add("Sana")           # add one item
print(employees)
# Expected output:
# {'Amit', 'Priya', 'Karan', 'Sana'}   # order may vary

employees.update(["Vikram", "Neha"])  # add multiple items
print(employees)
# Expected output:
# {'Amit', 'Priya', 'Karan', 'Sana', 'Vikram', 'Neha'}   # order may vary

employees.remove("Karan")       # remove existing item (error if missing)
print(employees)
# Expected output:
# {'Amit', 'Priya', 'Sana', 'Vikram', 'Neha'}   # order may vary

employees.discard("Unknown")    # safe remove (no error if missing)
print(employees)
# Expected output:
# {'Amit', 'Priya', 'Sana', 'Vikram', 'Neha'}   # order may vary

removed_name = employees.pop()  # remove and return a random item
print(removed_name)
print(employees)
# Expected output:
# <one employee name>
# <remaining employees>   # exact values depend on pop()


# ------------------------------------------------------------
# 3. Duplicate removal
# ------------------------------------------------------------
# Sets keep only unique values

raw_marks = [80, 90, 80, 70, 90, 85]
unique_marks = set(raw_marks)
print(unique_marks)
# Expected output:
# {80, 90, 70, 85}   # order may vary

# Convert back to a list if you need a list of unique values
unique_marks_list = list(unique_marks)
print(unique_marks_list)
# Expected output:
# [80, 90, 70, 85]   # order may vary

product_skus = {"SKU1", "SKU2", "SKU1", "SKU3"}
print(product_skus)
# Expected output:
# {'SKU1', 'SKU2', 'SKU3'}   # order may vary


# ------------------------------------------------------------
# 4. Union, intersection, difference, symmetric difference
# ------------------------------------------------------------
math_students = {"Aisha", "Rohan", "Meera", "Kabir"}
science_students = {"Rohan", "Sana", "Kabir", "Neha"}

# Union: students in either subject
all_students = math_students.union(science_students)
print(all_students)
# Expected output:
# {'Aisha', 'Rohan', 'Meera', 'Kabir', 'Sana', 'Neha'}   # order may vary

# Intersection: students in both subjects
both_subjects = math_students.intersection(science_students)
print(both_subjects)
# Expected output:
# {'Rohan', 'Kabir'}   # order may vary

# Difference: math students not in science
only_math = math_students.difference(science_students)
print(only_math)
# Expected output:
# {'Aisha', 'Meera'}   # order may vary

# Symmetric difference: students in exactly one subject
one_subject_only = math_students.symmetric_difference(science_students)
print(one_subject_only)
# Expected output:
# {'Aisha', 'Meera', 'Sana', 'Neha'}   # order may vary

# Operator shortcuts
print(math_students | science_students)  # union
print(math_students & science_students)  # intersection
print(math_students - science_students)  # difference
print(math_students ^ science_students)  # symmetric difference
# Expected output:
# {'Aisha', 'Rohan', 'Meera', 'Kabir', 'Sana', 'Neha'}   # order may vary
# {'Rohan', 'Kabir'}   # order may vary
# {'Aisha', 'Meera'}   # order may vary
# {'Aisha', 'Meera', 'Sana', 'Neha'}   # order may vary


# ------------------------------------------------------------
# 5. Set membership testing
# ------------------------------------------------------------
# Use 'in' and 'not in' to check if a value exists

available_products = {"Mouse", "Keyboard", "Monitor", "Webcam"}

print("Mouse" in available_products)
print("Speaker" in available_products)
print("Laptop" not in available_products)
# Expected output:
# True
# False
# True

# Practical attendance check
present_today = {"STU101", "STU104", "STU107"}
student_to_check = "STU104"

if student_to_check in present_today:
    print("Student is present")
# Expected output:
# Student is present
