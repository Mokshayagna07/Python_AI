# Dataclasses help you create simple classes that mainly store data.
# They reduce boilerplate code like writing __init__ by hand.
# Python can auto-create useful methods such as __init__ and __repr__.
# They are great for configs, API records, and AI model settings.
# This file shows fields, defaults, equality, and field().

from dataclasses import dataclass, field

# ------------------------------------------------------------
# 1. @dataclass basics
# ------------------------------------------------------------
# @dataclass tells Python to generate helpful methods for this class

@dataclass
class Employee:
    # These are fields: data stored in each Employee object
    employee_id: str
    name: str
    department: str
    salary: float


# Automatically generated __init__ lets us create objects like this:
emp1 = Employee("EMP101", "Neha", "HR", 45000.0)
print(emp1.name)
print(emp1.department)
# Expected output:
# Neha
# HR


# ------------------------------------------------------------
# 2. Automatically generated __repr__
# ------------------------------------------------------------
# __repr__ gives a readable text form of the object

print(emp1)
# Expected output:
# Employee(employee_id='EMP101', name='Neha', department='HR', salary=45000.0)


# ------------------------------------------------------------
# 3. Automatically generated __eq__
# ------------------------------------------------------------
# Two dataclass objects are equal if all their field values match

emp2 = Employee("EMP101", "Neha", "HR", 45000.0)
emp3 = Employee("EMP102", "Amit", "Sales", 40000.0)

print(emp1 == emp2)  # True because all fields match
print(emp1 == emp3)  # False because values differ
# Expected output:
# True
# False


# ------------------------------------------------------------
# 4. Default values
# ------------------------------------------------------------
# Fields with defaults must come after fields without defaults

@dataclass
class Product:
    name: str
    price: float
    in_stock: bool = True          # default value
    currency: str = "INR"          # default value


mouse = Product("Wireless Mouse", 499.0)
keyboard = Product("Keyboard", 999.0, in_stock=False)

print(mouse)
print(keyboard)
# Expected output:
# Product(name='Wireless Mouse', price=499.0, in_stock=True, currency='INR')
# Product(name='Keyboard', price=999.0, in_stock=False, currency='INR')


# ------------------------------------------------------------
# 5. field() for special default behavior
# ------------------------------------------------------------
# Use field() when the default should be a new list/dict each time
# Avoid writing tags: list[str] = [] because that shared list is unsafe

@dataclass
class Student:
    name: str
    grade: str
    subjects: list[str] = field(default_factory=list)
    # default_factory=list creates a fresh empty list for each student


student1 = Student("Aisha", "10th")
student1.subjects.append("Math")
student1.subjects.append("Science")

student2 = Student("Rohan", "10th")
print(student1.subjects)
print(student2.subjects)  # still empty, not shared with student1
# Expected output:
# ['Math', 'Science']
# []


# ------------------------------------------------------------
# 6. Practical AI model configuration example
# ------------------------------------------------------------
# In AI engineering, configs are often stored as clean data objects.
# In FastAPI, similar objects can represent request/response models.

@dataclass
class AIModelConfig:
    model_name: str
    temperature: float = 0.2
    max_tokens: int = 256
    top_p: float = 0.9
    stop_words: list[str] = field(default_factory=list)


chat_config = AIModelConfig(model_name="gpt-mini")
chat_config.stop_words.append("END")

summary_config = AIModelConfig(
    model_name="summarizer-v1",
    temperature=0.0,
    max_tokens=120,
)

print(chat_config)
print(summary_config)
# Expected output:
# AIModelConfig(model_name='gpt-mini', temperature=0.2, max_tokens=256, top_p=0.9, stop_words=['END'])
# AIModelConfig(model_name='summarizer-v1', temperature=0.0, max_tokens=120, top_p=0.9, stop_words=[])


# FastAPI-related idea:
# You can convert dataclass-like structures into API payloads easily.
def config_to_dict(config: AIModelConfig) -> dict:
    return {
        "model_name": config.model_name,
        "temperature": config.temperature,
        "max_tokens": config.max_tokens,
        "top_p": config.top_p,
        "stop_words": config.stop_words,
    }


print(config_to_dict(summary_config))
# Expected output:
# {'model_name': 'summarizer-v1', 'temperature': 0.0, 'max_tokens': 120, 'top_p': 0.9, 'stop_words': []}
