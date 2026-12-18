# File handling lets Python read and write data on disk.
# Use it to save student records, logs, and product lists.
# open() connects your program to a file using a mode.
# The with statement closes the file automatically.
# This file covers read, write, append, and common modes.

# ------------------------------------------------------------
# 1. open() and file modes
# ------------------------------------------------------------
# Common modes:
# "r"  - read (file must exist)
# "w"  - write (creates file or overwrites existing content)
# "a"  - append (adds new content at the end)
# "x"  - create (fails if file already exists)
# "r+" - read and write

# We will use a sample student file for practice
student_file_name = "sample_students.txt"


# ------------------------------------------------------------
# 2. Writing to a file ("w")
# ------------------------------------------------------------
# "w" creates the file if it does not exist
# Warning: "w" erases old content if the file already exists

student_file = open(student_file_name, "w")
student_file.write("Aisha,88\n")
student_file.write("Rohan,75\n")
student_file.close()  # always close when not using with
print("Student file created.")
# Expected output:
# Student file created.


# ------------------------------------------------------------
# 3. Reading a file ("r")
# ------------------------------------------------------------
# read()     -> whole file as one string
# readline() -> one line
# readlines()-> list of all lines

student_file = open(student_file_name, "r")
file_content = student_file.read()
student_file.close()
print(file_content)
# Expected output:
# Aisha,88
# Rohan,75


# ------------------------------------------------------------
# 4. Appending to a file ("a")
# ------------------------------------------------------------
# "a" keeps old data and adds new text at the end

student_file = open(student_file_name, "a")
student_file.write("Meera,92\n")
student_file.close()
print("New student appended.")
# Expected output:
# New student appended.


# ------------------------------------------------------------
# 5. with statement (recommended)
# ------------------------------------------------------------
# with automatically closes the file, even if an error happens

with open(student_file_name, "r") as student_file:
    lines = student_file.readlines()

for line in lines:
    print(line.strip())  # strip() removes extra newline characters
# Expected output:
# Aisha,88
# Rohan,75
# Meera,92


# ------------------------------------------------------------
# 6. Practical example: product inventory
# ------------------------------------------------------------
product_file_name = "sample_products.txt"

# Write product records
with open(product_file_name, "w") as product_file:
    product_file.write("Mouse,499,12\n")
    product_file.write("Keyboard,999,8\n")

# Append one more product
with open(product_file_name, "a") as product_file:
    product_file.write("Monitor,7500,5\n")

# Read and display inventory
print("Product Inventory:")
with open(product_file_name, "r") as product_file:
    for product_line in product_file:
        name, price, stock = product_line.strip().split(",")
        print(name, "| Price:", price, "| Stock:", stock)
# Expected output:
# Product Inventory:
# Mouse | Price: 499 | Stock: 12
# Keyboard | Price: 999 | Stock: 8
# Monitor | Price: 7500 | Stock: 5


# ------------------------------------------------------------
# 7. Reading one line at a time
# ------------------------------------------------------------
with open(student_file_name, "r") as student_file:
    first_line = student_file.readline()
    second_line = student_file.readline()

print("First record:", first_line.strip())
print("Second record:", second_line.strip())
# Expected output:
# First record: Aisha,88
# Second record: Rohan,75


# ------------------------------------------------------------
# 8. Safe file reading with exception handling
# ------------------------------------------------------------
try:
    with open("missing_file.txt", "r") as missing_file:
        print(missing_file.read())
except FileNotFoundError:
    print("File not found. Please check the file name.")
# Expected output:
# File not found. Please check the file name.


# Note:
# This script creates sample_students.txt and sample_products.txt
# in the same folder where you run the program.
