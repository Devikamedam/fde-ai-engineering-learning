"""
FDE AI Engineering
Day 01 - Python Fundamentals

Topics:
1. Introduction to Python
2. Dynamic Typing
3. Identifiers and Variables
4. Case Sensitivity
5. Identifier Naming Rules
6. Python Keywords
7. Naming Conventions
8. Built-in Functions
9. Algorithms
10. Functions and Identifiers
"""

# ==========================================
# 1. Introduction to Python
# ==========================================

import builtins
import keyword
print("Hello, Python!")
print("Welcome to FDE AI Engineering")


# ==========================================
# 2. Dynamic Typing
# ==========================================

a = 10
print(a)
print(type(a))

a = "Python"
print(a)
print(type(a))


# ==========================================
# 3. Identifiers and Variables
# ==========================================

server_name = "AWS EC2"
port = 8080

print(server_name)
print(port)


# ==========================================
# 4. Case Sensitivity
# ==========================================

name = "Python"
NAME = "DevOps"

print(name)
print(NAME)


# ==========================================
# 5. Valid Identifier Names
# ==========================================

a = 5
A = 10
a2 = 20
_a = 30
a_2 = 40

print(a)
print(A)
print(a2)
print(_a)
print(a_2)


# ==========================================
# 6. Invalid Identifier Examples
# ==========================================

# The following examples are invalid.
# They are commented out to prevent errors.

# 2a = 7
# @a = 9
# server-name = "AWS"
# server name = "AWS"
# if = 10


# ==========================================
# 7. Python Keywords
# ==========================================


print("Python Keywords:")
print(keyword.kwlist)

print("Total Keywords:")
print(len(keyword.kwlist))


# ==========================================
# 8. Naming Conventions
# ==========================================

server_name = "Production Server"
database_name = "CustomerDB"

MAX_RETRIES = 3
DEFAULT_PORT = 8080

print(server_name)
print(database_name)
print(MAX_RETRIES)
print(DEFAULT_PORT)


# ==========================================
# 9. Built-in Functions
# ==========================================

numbers = [10, 20, 30]

print(len(numbers))
print(sum(numbers))
print(type(numbers))


# ==========================================
# 10. Algorithm - Add Two Numbers
# ==========================================

x = 5
y = 4

z = x + y

print("Addition Result:", z)


# ==========================================
# 11. Functions and Identifiers
# ==========================================

def my_function():
    a = 3
    b = 4
    c = a + b
    return c


print("Function Result:", my_function())


# ==========================================
# 12. Explore Built-in Names
# ==========================================


print("Number of Built-in Names:")
print(len(dir(builtins)))


print("Day 01 Python Fundamentals Completed!")
