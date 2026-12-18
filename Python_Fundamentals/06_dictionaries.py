# Dictionaries store data as key-value pairs.
# Keys act like labels that map to related values.
# They are ideal for student records and product details.
# You can add, update, delete, and loop through pairs.
# This file covers access methods, iteration, and comprehension.

# ------------------------------------------------------------
# 1. Creating dictionaries
# ------------------------------------------------------------
student = {
    "name": "Aisha",
    "age": 16,
    "grade": "10th",
    "marks": 88
}

product = dict(name="Wireless Mouse", price=499, in_stock=True)
empty_record = {}

print(student)
print(product)
print(empty_record)
# Expected output:
# {'name': 'Aisha', 'age': 16, 'grade': '10th', 'marks': 88}
# {'name': 'Wireless Mouse', 'price': 499, 'in_stock': True}
# {}


# ------------------------------------------------------------
# 2. Accessing and updating values
# ------------------------------------------------------------
employee = {
    "id": "EMP101",
    "name": "Rohan",
    "department": "Sales",
    "salary": 42000
}

print(employee["name"])          # access with key
print(employee["salary"])
# Expected output:
# Rohan
# 42000

employee["salary"] = 45000       # update an existing value
employee["department"] = "Marketing"
print(employee)
# Expected output:
# {'id': 'EMP101', 'name': 'Rohan', 'department': 'Marketing', 'salary': 45000}


# ------------------------------------------------------------
# 3. Adding and deleting key-value pairs
# ------------------------------------------------------------
shopping_item = {"name": "Notebook", "price": 40}

shopping_item["quantity"] = 3          # add a new key-value pair
print(shopping_item)
# Expected output:
# {'name': 'Notebook', 'price': 40, 'quantity': 3}

del shopping_item["price"]             # delete a key-value pair
print(shopping_item)
# Expected output:
# {'name': 'Notebook', 'quantity': 3}


# ------------------------------------------------------------
# 4. keys(), values(), items()
# ------------------------------------------------------------
student_marks = {
    "Math": 85,
    "Science": 90,
    "English": 78
}

print(student_marks.keys())    # all keys
print(student_marks.values())  # all values
print(student_marks.items())   # all key-value pairs
# Expected output:
# dict_keys(['Math', 'Science', 'English'])
# dict_values([85, 90, 78])
# dict_items([('Math', 85), ('Science', 90), ('English', 78)])


# ------------------------------------------------------------
# 5. get(), update(), pop()
# ------------------------------------------------------------
product_stock = {
    "Mouse": 12,
    "Keyboard": 8,
    "Monitor": 5
}

print(product_stock.get("Mouse"))          # safe access
print(product_stock.get("Laptop", 0))      # default if key missing
# Expected output:
# 12
# 0

product_stock.update({"Keyboard": 10, "Webcam": 6})  # update and add
print(product_stock)
# Expected output:
# {'Mouse': 12, 'Keyboard': 10, 'Monitor': 5, 'Webcam': 6}

removed_qty = product_stock.pop("Monitor")  # remove key and return value
print(removed_qty)
print(product_stock)
# Expected output:
# 5
# {'Mouse': 12, 'Keyboard': 10, 'Webcam': 6}


# ------------------------------------------------------------
# 6. Dictionary iteration and dictionary comprehension
# ------------------------------------------------------------
employees = {
    "EMP101": "Neha",
    "EMP102": "Amit",
    "EMP103": "Sana"
}

# Iterate over keys
for emp_id in employees:
    print(emp_id, employees[emp_id])
# Expected output:
# EMP101 Neha
# EMP102 Amit
# EMP103 Sana

# Iterate over key-value pairs
for emp_id, emp_name in employees.items():
    print(emp_id + " -> " + emp_name)
# Expected output:
# EMP101 -> Neha
# EMP102 -> Amit
# EMP103 -> Sana

# Dictionary comprehension: increase each mark by 5
old_marks = {"Math": 70, "Science": 80, "English": 75}
new_marks = {subject: score + 5 for subject, score in old_marks.items()}
print(new_marks)
# Expected output:
# {'Math': 75, 'Science': 85, 'English': 80}

# Keep only products priced under 500
prices = {"Pen": 20, "Bag": 450, "Chair": 1200, "Bottle": 199}
budget_products = {name: price for name, price in prices.items() if price < 500}
print(budget_products)
# Expected output:
# {'Pen': 20, 'Bag': 450, 'Bottle': 199}
