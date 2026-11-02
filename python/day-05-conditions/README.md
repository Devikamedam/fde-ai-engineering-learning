# Python Day 05 — Conditional Statements

## Topics Covered

1. if statement
2. if-else statement
3. if-elif-else statement
4. Multiple independent if statements
5. Difference between if and elif

## 1. if Statement

Executes code only when the condition is True.

```python
age = 20

if age >= 18:
    print("Eligible to vote")
```

## 2. if-else Statement

Executes one block when the condition is True and another when it is False.

```python
age = 16

if age >= 18:
    print("Eligible")
else:
    print("Not eligible")
```

## 3. if-elif-else Statement

Checks conditions in order and executes only the first matching block.

```python
marks = 75

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")
```

Output:

```text
Grade B
```

## 4. Multiple Independent if Statements

Each condition is checked separately.

```python
marks = 75

if marks >= 90:
    print("Grade A")

if marks >= 75:
    print("Grade B")

if marks >= 60:
    print("Grade C")
```

Output:

```text
Grade B
Grade C
```

## 5. Difference Between if and elif

| if                                                 | elif                                                        |
| -------------------------------------------------- | ----------------------------------------------------------- |
| Can start a conditional statement                  | Must follow an if or elif                                   |
| Independent if statements are evaluated separately | Checked only if previous conditions in the chain were False |
| Multiple blocks may execute                        | Only one branch in an if-elif-else chain executes           |

## Key Takeaways

- `if` checks a condition.
- `else` handles the remaining case.
- `elif` checks additional conditions.
- Indentation is mandatory in Python.
- Independent `if` statements can execute multiple blocks.
- An `if-elif-else` chain executes at most one branch.
