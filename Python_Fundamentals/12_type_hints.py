# Type hints tell readers and tools what type a value should be.
# They do not change how Python runs your code at runtime.
# They make APIs and AI pipelines easier to understand and check.
# Editors and tools can catch type mistakes before you run code.
# This file covers basic annotations used in FastAPI-style code.

from typing import Any, Optional, Union

# ------------------------------------------------------------
# 1. Basic variable type annotations
# ------------------------------------------------------------
# Syntax: variable_name: type = value

user_name: str = "Aisha"
user_age: int = 16
is_active: bool = True
score: float = 92.5

print(user_name, user_age, is_active, score)
# Expected output:
# Aisha 16 True 92.5


# ------------------------------------------------------------
# 2. Function parameter type hints
# ------------------------------------------------------------
# Put types after each parameter name

def greet_user(name: str, age: int) -> None:
    # -> None means this function returns nothing useful
    print("Hello,", name, "- age:", age)


greet_user("Rohan", 18)
# Expected output:
# Hello, Rohan - age: 18


# ------------------------------------------------------------
# 3. Function return types
# ------------------------------------------------------------
# -> type shows what the function gives back

def calculate_average(mark1: int, mark2: int, mark3: int) -> float:
    total = mark1 + mark2 + mark3
    return total / 3


average_marks: float = calculate_average(80, 90, 70)
print(average_marks)
# Expected output:
# 80.0


# ------------------------------------------------------------
# 4. list type hints
# ------------------------------------------------------------
# list[str] means a list that should contain strings
# list[int] means a list that should contain integers

student_names: list[str] = ["Aisha", "Meera", "Kabir"]
model_scores: list[float] = [0.91, 0.88, 0.95]

print(student_names)
print(model_scores)
# Expected output:
# ['Aisha', 'Meera', 'Kabir']
# [0.91, 0.88, 0.95]


def count_students(names: list[str]) -> int:
    return len(names)


print(count_students(student_names))
# Expected output:
# 3


# ------------------------------------------------------------
# 5. dict type hints
# ------------------------------------------------------------
# dict[key_type, value_type]

employee: dict[str, str] = {
    "id": "EMP101",
    "name": "Neha",
    "department": "HR",
}

product_stock: dict[str, int] = {
    "Mouse": 12,
    "Keyboard": 8,
}

print(employee["name"])
print(product_stock["Mouse"])
# Expected output:
# Neha
# 12


# ------------------------------------------------------------
# 6. Optional
# ------------------------------------------------------------
# Optional[str] means: str or None
# Useful when a value may be missing

def find_email(user_id: str) -> Optional[str]:
    emails = {"U1": "aisha@email.com", "U2": "rohan@email.com"}
    return emails.get(user_id)  # returns None if key is missing


print(find_email("U1"))
print(find_email("U9"))
# Expected output:
# aisha@email.com
# None


# ------------------------------------------------------------
# 7. Union
# ------------------------------------------------------------
# Union[int, str] means the value can be int or str
# In modern Python you can also write: int | str

UserId = Union[int, str]


def format_user_id(user_id: UserId) -> str:
    return "USER-" + str(user_id)


print(format_user_id(101))
print(format_user_id("A12"))
# Expected output:
# USER-101
# USER-A12


# ------------------------------------------------------------
# 8. Any
# ------------------------------------------------------------
# Any means "any type is allowed"
# Use it carefully; prefer clearer types when possible

def show_value(value: Any) -> None:
    print("Value:", value)


show_value(42)
show_value("Hello AI")
show_value([1, 2, 3])
# Expected output:
# Value: 42
# Value: Hello AI
# Value: [1, 2, 3]


# ------------------------------------------------------------
# 9. Practical AI + FastAPI-style example
# ------------------------------------------------------------
# FastAPI uses type hints to validate request data automatically.
# AI code uses type hints to document model inputs and outputs.

def prepare_prompt(user_text: str, max_tokens: int = 100) -> dict[str, Union[str, int]]:
    # Returns a simple request payload for an AI model
    return {
        "prompt": user_text,
        "max_tokens": max_tokens,
    }


def predict_label(confidence: float) -> str:
    if confidence >= 0.8:
        return "positive"
    return "negative"


ai_request = prepare_prompt("Summarize this student report", 50)
print(ai_request)
print(predict_label(0.91))
# Expected output:
# {'prompt': 'Summarize this student report', 'max_tokens': 50}
# positive


# FastAPI-style function shape (conceptual example)
def create_user(name: str, age: int, email: Optional[str] = None) -> dict[str, Any]:
    # In FastAPI, these hints help build docs and validate inputs
    return {
        "name": name,
        "age": age,
        "email": email,
    }


print(create_user("Priya", 25, "priya@email.com"))
# Expected output:
# {'name': 'Priya', 'age': 25, 'email': 'priya@email.com'}
