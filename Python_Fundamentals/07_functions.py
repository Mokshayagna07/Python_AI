# Functions are reusable blocks of code that perform a task.
# They help organize programs and avoid repeating the same logic.
# You define a function once and call it whenever needed.
# Functions can take inputs and return results.
# This file covers arguments, lambda, and variable scope.

# ------------------------------------------------------------
# 1. Defining and calling functions
# ------------------------------------------------------------
def greet_student():
    # A simple function with no parameters
    print("Welcome to class!")

greet_student()  # call the function
# Expected output:
# Welcome to class!


# ------------------------------------------------------------
# 2. Parameters and arguments
# ------------------------------------------------------------
# Parameter: name listed in the function definition
# Argument: actual value passed when calling the function

def show_employee(employee_name, department):
    print(employee_name + " works in " + department)

show_employee("Priya", "Finance")
show_employee("Amit", "Sales")
# Expected output:
# Priya works in Finance
# Amit works in Sales


# ------------------------------------------------------------
# 3. Return statement
# ------------------------------------------------------------
# return sends a result back to the caller

def calculate_total(price, quantity):
    total = price * quantity
    return total

bill_amount = calculate_total(250, 3)
print(bill_amount)
# Expected output:
# 750

def average_marks(mark1, mark2, mark3):
    return (mark1 + mark2 + mark3) / 3

student_average = average_marks(80, 90, 70)
print(student_average)
# Expected output:
# 80.0


# ------------------------------------------------------------
# 4. Default arguments
# ------------------------------------------------------------
# If a caller skips an argument, the default value is used

def create_student_card(name, grade="10th"):
    print(name + " - Grade: " + grade)

create_student_card("Meera")
create_student_card("Kabir", "12th")
# Expected output:
# Meera - Grade: 10th
# Kabir - Grade: 12th


# ------------------------------------------------------------
# 5. Keyword arguments
# ------------------------------------------------------------
# Pass arguments by name so order does not matter

def add_product(name, price, in_stock):
    print(name, price, in_stock)

add_product(price=999, in_stock=True, name="Keyboard")
# Expected output:
# Keyboard 999 True


# ------------------------------------------------------------
# 6. *args and **kwargs
# ------------------------------------------------------------
# *args: collect extra positional arguments into a tuple
# **kwargs: collect extra keyword arguments into a dictionary

def total_marks(*scores):
    # scores is a tuple of all passed marks
    return sum(scores)

print(total_marks(80, 85, 90))
print(total_marks(70, 75))
# Expected output:
# 255
# 145

def show_employee_details(**details):
    # details is a dictionary of named values
    for key, value in details.items():
        print(key + ":", value)

show_employee_details(name="Neha", role="Analyst", salary=48000)
# Expected output:
# name: Neha
# role: Analyst
# salary: 48000


# ------------------------------------------------------------
# 7. Lambda functions
# ------------------------------------------------------------
# Lambda creates a small anonymous function in one line

square = lambda number: number * number
print(square(6))
# Expected output:
# 36

# Practical example: calculate discounted price
apply_discount = lambda price, percent: price - (price * percent / 100)
print(apply_discount(1000, 10))
# Expected output:
# 900.0

# Using lambda with sorted()
students = [("Aisha", 88), ("Rohan", 75), ("Meera", 92)]
sorted_by_marks = sorted(students, key=lambda student: student[1])
print(sorted_by_marks)
# Expected output:
# [('Rohan', 75), ('Aisha', 88), ('Meera', 92)]


# ------------------------------------------------------------
# 8. Scope: local and global variables
# ------------------------------------------------------------
# Local: created inside a function, available only there
# Global: created outside functions, available across the file

school_name = "Green Valley High"  # global variable

def print_school():
    print(school_name)  # reading a global variable is allowed

print_school()
# Expected output:
# Green Valley High

def set_local_score():
    score = 95          # local variable
    print(score)

set_local_score()
# Expected output:
# 95
# print(score) would fail here because score is local

# Modify a global variable with the global keyword
attendance_count = 0

def mark_present():
    global attendance_count
    attendance_count += 1

mark_present()
mark_present()
print(attendance_count)
# Expected output:
# 2
