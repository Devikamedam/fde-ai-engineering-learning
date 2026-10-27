# Python Day 01 — Python Fundamentals

## Topics Covered

1. Introduction to Python
2. Features of Python
3. Python Execution Process
4. What Is an Algorithm?
5. Identifiers and Variables
6. Rules for Naming Identifiers
7. Python Keywords
8. Python Naming Conventions
9. Built-in Names
10. Identifiers vs. Variables

---

## 1. What Is Python?

Python is a high-level, general-purpose programming language.

It is widely used in:

- Web Development
- Automation and Scripting
- Cloud and DevOps
- Data Engineering
- Machine Learning
- Artificial Intelligence
- Generative AI

Example:

```python
print("Hello, Python!")
```

Output:

```text
Hello, Python!
```

## 2. Features of Python

### High-Level Language

Python uses human-readable syntax, making programs easier to write, understand, and maintain.

### General-Purpose Language

Python can be used to develop different types of applications.

Examples:

- Django and FastAPI for web applications
- Boto3 for AWS automation
- Pandas for data analysis
- PyTorch for machine learning

### Dynamically Typed Language

Python determines the type of an object at runtime.

```python
a = 10
a = "Python"

print(a)
```

Output:

```text
Python
```

The same variable name can be assigned values of different types.

### Interpreted Language

Python is commonly called an interpreted language.

In CPython, source code is compiled into bytecode, which is then executed by the Python Virtual Machine.

## 3. Python Execution Process

```text
Python Source Code (.py)
          |
          v
    Python Compiler
          |
          v
       Bytecode
          |
          v
Python Virtual Machine (PVM)
          |
          v
        Output
```

**Explanation:**

1. A developer writes Python source code.
2. Python compiles the source code into bytecode.
3. The Python Virtual Machine executes the bytecode.
4. The program produces the required output.

## 4. What Is an Algorithm?

An algorithm is a step-by-step procedure used to solve a problem.

### Example: Add Two Numbers

Algorithm:

1. Start.
2. Assign the first number.
3. Assign the second number.
4. Add both numbers.
5. Display the result.
6. Stop.

Python implementation:

```python
a = 5
b = 4

result = a + b

print(result)
```

Output:

```text
9
```

## 5. Identifiers and Variables

### Identifier

An identifier is a name used to identify a variable, function, class, or other program element.

### Variable

A variable is a name that refers to a value or object.

Example:

```python
server_name = "web-server"
port = 8080

print(server_name)
print(port)
```

Here, `server_name` and `port` are identifiers used as variables.

## 6. Rules for Naming Identifiers

### Rule 1: Use Letters, Digits, and Underscores

Valid examples:

```python
name = "Python"
name1 = "DevOps"
_server = "AWS"
server_1 = "EC2"
```

### Rule 2: Identifiers Cannot Start with Digits

Invalid:

```python
# 2server = "AWS"
```

Valid:

```python
server2 = "AWS"
```

### Rule 3: Python Is Case-Sensitive

```python
name = "Python"
NAME = "DevOps"

print(name)
print(NAME)
```

Output:

```text
Python
DevOps
```

`name` and `NAME` are different identifiers.

### Rule 4: Keywords Cannot Be Used as Identifiers

Invalid:

```python
# if = 10
# for = 20
# while = 30
```

### Rule 5: Spaces and Hyphens Are Not Allowed

Invalid:

```python
# server name = "AWS"
# server-name = "AWS"
```

Valid:

```python
server_name = "AWS"
```

## 7. Python Keywords

Keywords are reserved words with special meanings in Python.

Examples:

- if
- else
- for
- while
- def
- class
- return
- import

We cannot use these words as ordinary variable names.

To display Python keywords:

```python
import keyword

print(keyword.kwlist)
print(len(keyword.kwlist))
```

The number of keywords depends on the Python version.

## 8. Python Naming Conventions

Python recommends meaningful variable names.

### snake_case

Use lowercase letters separated by underscores.

```python
server_name = "web-server"
database_name = "production_db"
instance_type = "t3.micro"
```

### UPPER_SNAKE_CASE

Commonly used for constants.

```python
MAX_RETRIES = 3
DEFAULT_PORT = 8080
```

Python does not enforce constants, but uppercase naming indicates that a value should not normally be changed.

## 9. Built-in Names

Python provides built-in functions and other predefined names.

Examples:

```python
print()
len()
type()
sum()
```

Avoid using built-in names as variable names.

Bad example:

```python
# list = [1, 2, 3]
```

Preferred:

```python
numbers = [1, 2, 3]
```

To explore built-in names:

```python
import builtins

print(dir(builtins))
```

## 10. Identifiers vs. Variables

| Identifier                                   | Variable                         |
| -------------------------------------------- | -------------------------------- |
| A name used to identify a program element    | A name referring to an object    |
| Can name functions, classes, variables, etc. | Used to access values or objects |
| Example: `my_function`                       | Example: `server_name`           |

Example:

```python
def my_function():
    a = 3
    b = 4
    c = a + b
    return c

print(my_function())
```

Explanation:

- `my_function` is a function identifier.
- `a`, `b`, and `c` are identifiers used as variables.

---

## Key Takeaways

- Python is a high-level, general-purpose language.
- Python supports dynamic typing.
- CPython compiles source code into bytecode.
- An algorithm describes steps for solving a problem.
- Identifiers must follow Python naming rules.
- Python identifiers are case-sensitive.
- Keywords cannot be used as variable names.
- snake_case is recommended for variables and functions.
- Avoid shadowing built-in names.

---

## Day 01 — Summary

This lesson introduces Python fundamentals, program execution, algorithms, identifiers, variables, keywords, and naming conventions.

These concepts provide the foundation for Python programming, automation, backend development, and AI engineering.
