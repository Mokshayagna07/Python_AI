# Decorators wrap a function to add extra behavior around it.
# They help you reuse logging, timing, or auth checks cleanly.
# In FastAPI, decorator-like patterns are used for routes and deps.
# Understanding closures makes decorator code much clearer.
# This file moves from function objects to practical decorators.

import functools
import time

# ------------------------------------------------------------
# 1. Functions as objects
# ------------------------------------------------------------
# In Python, functions can be stored in variables and passed around

def welcome(name: str) -> str:
    return "Welcome, " + name


greet = welcome          # function object assigned to another name
print(greet("Aisha"))
# Expected output:
# Welcome, Aisha


def run_twice(func, value: str) -> None:
    # func is a function passed as an argument
    print(func(value))
    print(func(value))


run_twice(welcome, "Rohan")
# Expected output:
# Welcome, Rohan
# Welcome, Rohan


# ------------------------------------------------------------
# 2. Inner functions
# ------------------------------------------------------------
# A function defined inside another function is an inner function

def outer_message(message: str):
    def inner_print():
        print("Inner says:", message)

    inner_print()


outer_message("Hello from nested function")
# Expected output:
# Inner says: Hello from nested function


# ------------------------------------------------------------
# 3. Closures
# ------------------------------------------------------------
# A closure remembers values from the enclosing scope

def make_multiplier(factor: int):
    def multiply(number: int) -> int:
        return number * factor  # remembers factor

    return multiply


double = make_multiplier(2)
triple = make_multiplier(3)
print(double(5))
print(triple(5))
# Expected output:
# 10
# 15


# ------------------------------------------------------------
# 4. Basic decorator function
# ------------------------------------------------------------
# A decorator takes a function and returns a wrapped version

def simple_logger(func):
    def wrapper(*args, **kwargs):
        print("Calling:", func.__name__)
        result = func(*args, **kwargs)
        print("Finished:", func.__name__)
        return result

    return wrapper


def add_marks(math: int, science: int) -> int:
    return math + science


# Manual decoration (without @ syntax)
add_marks = simple_logger(add_marks)
print(add_marks(80, 90))
# Expected output:
# Calling: add_marks
# Finished: add_marks
# 170


# ------------------------------------------------------------
# 5. @decorator syntax
# ------------------------------------------------------------
# @decorator above a function is shorthand for decoration

def announce(func):
    def wrapper(*args, **kwargs):
        print("Start task")
        result = func(*args, **kwargs)
        print("End task")
        return result

    return wrapper


@announce
def create_product(name: str, price: float) -> str:
    return name + " costs " + str(price)


print(create_product("Mouse", 499.0))
# Expected output:
# Start task
# End task
# Mouse costs 499.0


# ------------------------------------------------------------
# 6. functools.wraps
# ------------------------------------------------------------
# wraps keeps the original function name and docstring

def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print("Time taken:", round(end - start, 4), "seconds")
        return result

    return wrapper


@timer
def slow_sum(limit: int) -> int:
    """Add numbers from 1 to limit."""
    total = 0
    for number in range(1, limit + 1):
        total += number
    return total


print(slow_sum(1000))
print("Function name:", slow_sum.__name__)
# Expected output:
# Time taken: <small number> seconds
# 500500
# Function name: slow_sum


# ------------------------------------------------------------
# 7. Decorators with arguments
# ------------------------------------------------------------
# Extra decorator arguments need one more nested function layer

def require_role(required_role: str):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(user_role: str, *args, **kwargs):
            # Simple auth-style check, similar to FastAPI dependency ideas
            if user_role != required_role:
                return "Access denied"
            return func(user_role, *args, **kwargs)

        return wrapper

    return decorator


@require_role("admin")
def delete_user(user_role: str, username: str) -> str:
    return "Deleted user: " + username


print(delete_user("guest", "Amit"))
print(delete_user("admin", "Amit"))
# Expected output:
# Access denied
# Deleted user: Amit


# ------------------------------------------------------------
# 8. Practical FastAPI / AI-style example
# ------------------------------------------------------------
# FastAPI uses decorators like @app.get("/users") to register routes.
# AI services often log each prediction call for monitoring.

def log_prediction(func):
    @functools.wraps(func)
    def wrapper(text: str) -> str:
        print("AI request received")
        label = func(text)
        print("AI response ready")
        return label

    return wrapper


@log_prediction
def classify_feedback(text: str) -> str:
    if "good" in text.lower():
        return "positive"
    return "neutral"


print(classify_feedback("This app is good"))
# Expected output:
# AI request received
# AI response ready
# positive
