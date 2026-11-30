# 2. Variables, Data Types, Input and Operators

A variable is a name referring to a value.
```python
student_name = "Asha"
age = 21
percentage = 87.5
is_placed = False
```
Use meaningful `snake_case` names. Python is case-sensitive.

## Common types
| Type | Example | Meaning |
|---|---|---|
| `int` | `25` | whole number |
| `float` | `25.5` | decimal |
| `str` | `"Python"` | text |
| `bool` | `True` | true/false |
| `NoneType` | `None` | no value |

Use `type(value)` to inspect a value.

## Input and conversion
`input()` returns a string. Convert it when required:
```python
age = int(input("Age: "))
height = float(input("Height: "))
```
Invalid conversion may raise `ValueError`.

## Operators
- Arithmetic: `+ - * / // % **`
- Comparison: `== != > < >= <=`
- Logical: `and or not`
- Assignment: `= += -= *=`
- Membership: `in`, `not in`
- Identity: `is`, `is not`

`=` assigns; `==` compares. Use f-strings for readable output:
```python
name = "Asha"
print(f"Hello, {name}")
```
Practice: ask for item name, quantity and price, then calculate a bill.
