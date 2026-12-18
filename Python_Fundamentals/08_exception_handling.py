# Exception handling helps your program deal with errors safely.
# Without it, one mistake can stop the whole program.
# Use try/except to catch problems and show clear messages.
# else and finally control what runs after success or always.
# This file also covers raise and simple custom exceptions.

# ------------------------------------------------------------
# 1. try and except
# ------------------------------------------------------------
# try: run code that might fail
# except: handle the error if something goes wrong

try:
    marks = int("eighty")  # this will cause a ValueError
    print(marks)
except ValueError:
    print("Please enter marks as a number.")
# Expected output:
# Please enter marks as a number.


# Real-world example: safe division of total marks
try:
    total_marks = 450
    subjects = 0
    average = total_marks / subjects
    print(average)
except ZeroDivisionError:
    print("Cannot divide by zero. Check number of subjects.")
# Expected output:
# Cannot divide by zero. Check number of subjects.


# Catching multiple exception types
try:
    products = ["Mouse", "Keyboard", "Monitor"]
    print(products[5])  # invalid index
except (IndexError, ValueError) as error:
    print("Something went wrong:", error)
# Expected output:
# Something went wrong: list index out of range


# ------------------------------------------------------------
# 2. else block
# ------------------------------------------------------------
# else runs only when no exception happens in try

try:
    price = float("499.50")
except ValueError:
    print("Invalid price.")
else:
    print("Price accepted:", price)
# Expected output:
# Price accepted: 499.5


# ------------------------------------------------------------
# 3. finally block
# ------------------------------------------------------------
# finally always runs, whether an error happened or not
# Useful for cleanup messages or closing resources

try:
    employee_id = int("EMP101")  # invalid number text
except ValueError:
    print("Employee ID must be a number.")
finally:
    print("Employee lookup finished.")
# Expected output:
# Employee ID must be a number.
# Employee lookup finished.


# Successful case with else and finally together
try:
    quantity = int("3")
except ValueError:
    print("Invalid quantity.")
else:
    print("Items in cart:", quantity)
finally:
    print("Checkout step complete.")
# Expected output:
# Items in cart: 3
# Checkout step complete.


# ------------------------------------------------------------
# 4. raise
# ------------------------------------------------------------
# raise lets you create/trigger an error on purpose
# Use it when input is valid Python but not valid for your logic

def check_student_age(age):
    if age < 5:
        raise ValueError("Student age is too low for enrollment.")
    print("Age accepted:", age)

try:
    check_student_age(3)
except ValueError as error:
    print(error)
# Expected output:
# Student age is too low for enrollment.

try:
    check_student_age(16)
except ValueError as error:
    print(error)
# Expected output:
# Age accepted: 16


# ------------------------------------------------------------
# 5. Custom exceptions
# ------------------------------------------------------------
# Create your own error type by inheriting from Exception

class OutOfStockError(Exception):
    """Raised when a product is not available."""
    pass


def buy_product(product_name, stock):
    if stock <= 0:
        raise OutOfStockError(product_name + " is out of stock.")
    print("Purchase successful:", product_name)


try:
    buy_product("Wireless Mouse", 0)
except OutOfStockError as error:
    print("Store message:", error)
# Expected output:
# Store message: Wireless Mouse is out of stock.

try:
    buy_product("USB Cable", 5)
except OutOfStockError as error:
    print("Store message:", error)
# Expected output:
# Purchase successful: USB Cable


# Practical student marks example
class InvalidMarksError(Exception):
    """Raised when marks are outside 0 to 100."""
    pass


def save_marks(student_name, marks):
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")
    print(student_name + " scored", marks)


try:
    save_marks("Aisha", 105)
except InvalidMarksError as error:
    print(error)
# Expected output:
# Marks must be between 0 and 100.
