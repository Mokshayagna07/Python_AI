# Modules are Python files that store reusable code.
# Packages are folders that group related modules together.
# Imports let you use code without rewriting it every time.
# Python also provides many built-in modules ready to use.
# This file shows imports, built-ins, and custom module ideas.

# ------------------------------------------------------------
# 1. What is a module?
# ------------------------------------------------------------
# Any .py file can be a module.
# Example: math_helpers.py can store calculation functions.
# Then another file can import and reuse those functions.


# ------------------------------------------------------------
# 2. Importing modules
# ------------------------------------------------------------
# Different import styles:

import math                         # import whole module
from random import choice           # import one item
import datetime as dt               # import with a short alias

print(math.sqrt(49))
# Expected output:
# 7.0

print(choice(["Aisha", "Rohan", "Meera"]))
# Expected output:
# <one student name from the list>

today = dt.date.today()
print("Today's date:", today)
# Expected output:
# Today's date: YYYY-MM-DD   (depends on the current date)


# ------------------------------------------------------------
# 3. Built-in modules (practical examples)
# ------------------------------------------------------------

# math: useful for marks and calculations
student_marks = [80, 90, 70]
average = sum(student_marks) / len(student_marks)
print("Average marks:", average)
print("Rounded average:", math.ceil(average))
# Expected output:
# Average marks: 80.0
# Rounded average: 80

# statistics: another built-in module for averages
import statistics

print("Mean marks:", statistics.mean(student_marks))
print("Median marks:", statistics.median(student_marks))
# Expected output:
# Mean marks: 80
# Median marks: 80

# os: work with folders and environment info
import os

print("Current folder:", os.getcwd())
# Expected output:
# Current folder: <your current working directory>

# json: save structured employee data as text
import json

employee = {
    "id": "EMP101",
    "name": "Neha",
    "department": "HR",
    "salary": 45000
}
employee_json = json.dumps(employee)
print(employee_json)
# Expected output:
# {"id": "EMP101", "name": "Neha", "department": "HR", "salary": 45000}


# ------------------------------------------------------------
# 4. Creating a custom module (explained)
# ------------------------------------------------------------
# Step 1: create a file named grade_utils.py with this code:
#
# def get_grade(marks):
#     if marks >= 90:
#         return "A"
#     elif marks >= 75:
#         return "B"
#     else:
#         return "C"
#
# Step 2: in another file, import and use it:
#
# import grade_utils
# print(grade_utils.get_grade(88))
#
# Expected output:
# B
#
# Note: We keep this as comments so we do not create extra files.


# Same logic shown here so beginners can still run an example
def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    else:
        return "C"


print("Aisha grade:", get_grade(88))
print("Kabir grade:", get_grade(93))
# Expected output:
# Aisha grade: B
# Kabir grade: A


# ------------------------------------------------------------
# 5. Creating a custom package (explained)
# ------------------------------------------------------------
# A package is a folder containing modules.
# Example structure:
#
# school_package/
#     __init__.py
#     students.py
#     employees.py
#
# __init__.py tells Python that the folder is a package.
#
# Example students.py content:
# def welcome_student(name):
#     return "Welcome, " + name
#
# Example usage from another file:
# from school_package.students import welcome_student
# print(welcome_student("Meera"))
#
# Expected output:
# Welcome, Meera


# ------------------------------------------------------------
# 6. Practical shopping example with a built-in module
# ------------------------------------------------------------
import random

products = ["Mouse", "Keyboard", "USB Cable", "Webcam"]
featured_product = random.choice(products)
print("Today's featured product:", featured_product)
# Expected output:
# Today's featured product: <one product from the list>

# Check available names inside a module
print("Some math functions:", dir(math)[:5])
# Expected output:
# Some math functions: ['__doc__', '__loader__', '__name__', '__package__', '__spec__']
# (Exact first items can vary slightly by Python version)
