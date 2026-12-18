# A virtual environment is an isolated Python workspace.
# It keeps each project's packages separate from others.
# This avoids version conflicts between different projects.
# Beginners use it before installing libraries with pip.
# This file explains create, activate, install, and freeze.

# ------------------------------------------------------------
# 1. What is a virtual environment?
# ------------------------------------------------------------
# Think of it like a clean school bag for one subject.
# Project A can use one package version.
# Project B can use a different version safely.
# The global Python install stays clean and unchanged.


# ------------------------------------------------------------
# 2. Why are virtual environments needed?
# ------------------------------------------------------------
# Example problem without virtual environments:
# - Project "school_app" needs requests version 2.28
# - Project "shop_app" needs requests version 2.31
# Installing both globally can break one project.
#
# With virtual environments:
# - each project has its own package folder
# - versions do not fight with each other


# ------------------------------------------------------------
# 3. Creating a virtual environment
# ------------------------------------------------------------
# Run these commands in the terminal (not inside Python):
#
# Windows:
#   python -m venv .venv
#
# macOS / Linux:
#   python3 -m venv .venv
#
# This creates a folder named .venv with an isolated Python.


# ------------------------------------------------------------
# 4. Activating a virtual environment
# ------------------------------------------------------------
# Windows PowerShell:
#   .\.venv\Scripts\Activate.ps1
#
# Windows Command Prompt:
#   .venv\Scripts\activate.bat
#
# macOS / Linux:
#   source .venv/bin/activate
#
# After activation, your prompt often shows (.venv).
# To leave the environment later, run:
#   deactivate


# ------------------------------------------------------------
# 5. Installing packages with pip
# ------------------------------------------------------------
# pip is Python's package installer.
# Use it only after activating your virtual environment.
#
# Examples:
#   pip install requests
#   pip install pandas
#   pip install flask
#
# Upgrade pip itself:
#   python -m pip install --upgrade pip
#
# Show installed packages:
#   pip list
#
# Uninstall a package:
#   pip uninstall requests


# ------------------------------------------------------------
# 6. requirements.txt
# ------------------------------------------------------------
# requirements.txt lists the packages your project needs.
# This helps teammates install the same setup quickly.
#
# Create the file from your current environment:
#   pip freeze > requirements.txt
#
# Example contents of requirements.txt:
#   requests==2.32.3
#   flask==3.0.3
#
# Install everything from the file:
#   pip install -r requirements.txt


# ------------------------------------------------------------
# 7. Simple workflow for a beginner project
# ------------------------------------------------------------
# 1) Open terminal in your project folder
# 2) python -m venv .venv
# 3) Activate the environment
# 4) pip install <package-name>
# 5) pip freeze > requirements.txt
# 6) Write and run your Python code


# ------------------------------------------------------------
# 8. Python checks related to environments
# ------------------------------------------------------------
# These lines help you understand which Python is running.

import sys
import os

print("Python executable:")
print(sys.executable)
# Expected output:
# Python executable:
# <path to python.exe>   (shows current interpreter path)

print("Virtual env active?:", sys.prefix != sys.base_prefix)
# Expected output:
# Virtual env active?: True   (if a venv is activated)
# Virtual env active?: False  (if using system Python)

print("sys.prefix:", sys.prefix)
# Expected output:
# sys.prefix: <environment path>


# ------------------------------------------------------------
# 9. Practical example idea
# ------------------------------------------------------------
# Imagine two folders:
#   school_marks_app/
#   shopping_cart_app/
#
# Each folder gets its own .venv and requirements.txt.
# school_marks_app might install pandas for marks analysis.
# shopping_cart_app might install flask for a small web app.
# Keeping them separate prevents package conflicts.


# ------------------------------------------------------------
# 10. Mini helper: remind user about common commands
# ------------------------------------------------------------
def show_venv_commands():
    commands = [
        "python -m venv .venv",
        ".\\.venv\\Scripts\\Activate.ps1",
        "pip install requests",
        "pip freeze > requirements.txt",
        "pip install -r requirements.txt",
        "deactivate",
    ]
    for command in commands:
        print(command)


print("Common virtual environment commands:")
show_venv_commands()
# Expected output:
# Common virtual environment commands:
# python -m venv .venv
# .\.venv\Scripts\Activate.ps1
# pip install requests
# pip freeze > requirements.txt
# pip install -r requirements.txt
# deactivate


# Note:
# Creating and activating environments is done in the terminal.
# This .py file teaches the idea and shows helpful checks in Python.
