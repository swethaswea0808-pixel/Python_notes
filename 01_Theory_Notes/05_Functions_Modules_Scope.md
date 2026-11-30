# 5. Functions, Modules and Scope

A function is reusable code defined with `def`. Parameters appear in the definition; arguments are supplied at the call.
```python
def greet(name):
    return f"Hello, {name}!"

print(greet("Asha"))
```
`return` sends a result to the caller; `print` displays a value.

Default and keyword arguments:
```python
def total(price, quantity=1):
    return price * quantity
print(total(100, quantity=3))
```
`*args` collects extra positional arguments; `**kwargs` collects extra keyword arguments. A lambda is a small anonymous expression.

A module is a Python file that can be imported:
```python
import math
print(math.sqrt(81))
```
Avoid naming your files after standard-library modules.

Use a main guard:
```python
def main():
    print("Start")

if __name__ == "__main__":
    main()
```
Local variables belong to a function call; module-level variables are global to that module. Prefer parameters and return values over changing global state. Docstrings describe functions, classes and modules.

Practice: write functions for arithmetic, prime checking and factorial calculation.
