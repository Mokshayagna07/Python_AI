# Variables store data values in named memory locations.
# They let you reuse and update values throughout a program.
# Python creates a variable when you assign a value with =.
# Variable names should be clear and follow naming rules.
# This file covers declaration, naming, multi-assignment, and reassignment.

# ------------------------------------------------------------
# 1. What are variables?
# ------------------------------------------------------------
# A variable is a name that refers to a value stored in memory.
# Use variables so you can work with data without hardcoding it repeatedly.

student_name = "Aisha"  # store a student's name
student_age = 16        # store a student's age
print(student_name)
print(student_age)
# Expected output:
# Aisha
# 16


# ------------------------------------------------------------
# 2. Variable declaration and assignment
# ------------------------------------------------------------
# In Python, you declare and assign in one step: name = value

product_name = "Wireless Mouse"
product_price = 499.0
product_in_stock = True

print(product_name)
print(product_price)
print(product_in_stock)
# Expected output:
# Wireless Mouse
# 499.0
# True


# ------------------------------------------------------------
# 3. Naming rules
# ------------------------------------------------------------
# Valid names: start with a letter or underscore, then letters/digits/underscores
# Invalid: cannot start with a digit, cannot use spaces or special symbols
# Style tip: use snake_case for variable names

employee_id = 1001
_employee_bonus = 2500
marks_math = 88
# 1st_marks = 90        # invalid: cannot start with a digit
# employee-name = "Raj" # invalid: hyphen not allowed
# class = "A"           # invalid: class is a reserved keyword

print(employee_id)
print(_employee_bonus)
print(marks_math)
# Expected output:
# 1001
# 2500
# 88


# ------------------------------------------------------------
# 4. Multiple variable assignment
# ------------------------------------------------------------
# Assign several variables in one line when the values are related

math_marks, science_marks, english_marks = 85, 90, 78
print(math_marks, science_marks, english_marks)
# Expected output:
# 85 90 78

# Assign the same value to multiple variables
city = state = country = "Unknown"
print(city, state, country)
# Expected output:
# Unknown Unknown Unknown

# Unpack a shopping cart total into useful labels
item_count, total_bill = 3, 1250.50
print(item_count)
print(total_bill)
# Expected output:
# 3
# 1250.5


# ------------------------------------------------------------
# 5. Reassigning variables
# ------------------------------------------------------------
# You can change a variable's value later; the old value is replaced

current_salary = 30000
print(current_salary)
# Expected output:
# 30000

current_salary = 35000  # salary updated after appraisal
print(current_salary)
# Expected output:
# 35000

# Variables can also be reassigned to a different type
status = "Pending"
print(status)
# Expected output:
# Pending

status = False  # now stores a boolean instead of text
print(status)
# Expected output:
# False

# Real-world example: update student attendance count
attendance = 0
attendance = attendance + 1  # student present today
attendance += 1              # present again next day
print(attendance)
# Expected output:
# 2
