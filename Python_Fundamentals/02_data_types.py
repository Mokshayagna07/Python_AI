# Data types tell Python what kind of value a variable holds.
# Common basic types are int, float, str, and bool.
# Choosing the right type keeps calculations and logic correct.
# You can check types with type() and isinstance().
# This file also shows safe conversion between these types.

# ------------------------------------------------------------
# 1. int, float, str, bool
# ------------------------------------------------------------
# int: whole numbers (marks, age, quantity)
# float: decimal numbers (price, percentage)
# str: text (names, product titles)
# bool: True or False (pass/fail, in stock)

student_age = 17                 # int
average_marks = 86.5             # float
student_name = "Kabir"           # str
has_passed = True                # bool

print(student_age)
print(average_marks)
print(student_name)
print(has_passed)
# Expected output:
# 17
# 86.5
# Kabir
# True


# Real-world shopping example
product_quantity = 4             # int
product_price = 249.99           # float
product_title = "USB Cable"      # str
is_available = False             # bool

print(product_quantity, product_price, product_title, is_available)
# Expected output:
# 4 249.99 USB Cable False


# ------------------------------------------------------------
# 2. type() function
# ------------------------------------------------------------
# type() returns the data type of a value or variable

employee_id = 5012
employee_salary = 45500.75
employee_role = "Analyst"
is_permanent = True

print(type(employee_id))
print(type(employee_salary))
print(type(employee_role))
print(type(is_permanent))
# Expected output:
# <class 'int'>
# <class 'float'>
# <class 'str'>
# <class 'bool'>


# ------------------------------------------------------------
# 3. Type conversion
# ------------------------------------------------------------
# Convert values when you need a different type for an operation

marks_text = "92"                # currently a string
marks_number = int(marks_text)   # convert text to int
print(marks_number)
print(type(marks_number))
# Expected output:
# 92
# <class 'int'>

price_int = 499
price_float = float(price_int)   # convert int to float
print(price_float)
# Expected output:
# 499.0

discount = 15.8
discount_as_int = int(discount)  # truncates decimal part
print(discount_as_int)
# Expected output:
# 15

quantity = 5
quantity_text = str(quantity)    # convert number to string for display
print("Items bought: " + quantity_text)
# Expected output:
# Items bought: 5

# bool conversion: non-empty/non-zero values become True
print(bool(0))
print(bool(1))
print(bool(""))
print(bool("Present"))
# Expected output:
# False
# True
# False
# True


# ------------------------------------------------------------
# 4. isinstance() function
# ------------------------------------------------------------
# isinstance(value, type) checks whether a value belongs to a type

exam_score = 78.5
student_code = "STU102"
is_enrolled = True

print(isinstance(exam_score, float))
print(isinstance(student_code, str))
print(isinstance(is_enrolled, bool))
print(isinstance(exam_score, int))   # False because 78.5 is float
# Expected output:
# True
# True
# True
# False


# Practical check before calculating total pay
hours_worked = 40
hourly_rate = 250.0

if isinstance(hours_worked, (int, float)) and isinstance(hourly_rate, (int, float)):
    total_pay = hours_worked * hourly_rate
    print(total_pay)
# Expected output:
# 10000.0
