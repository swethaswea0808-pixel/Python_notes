# 6. File Handling and Exceptions

Files preserve data after a program closes. Prefer `with open()` because it closes the file automatically.
```python
with open("notes.txt", "w", encoding="utf-8") as file:
    file.write("Python practice\n")
with open("notes.txt", "r", encoding="utf-8") as file:
    print(file.read())
```
Modes: `r` read, `w` write/overwrite, `a` append, `x` create only. `read`, `readline` and `readlines` are common read methods.

## Exceptions
```python
try:
    number = int(input("Number: "))
    print(100 / number)
except ValueError:
    print("Enter a whole number.")
except ZeroDivisionError:
    print("Cannot divide by zero.")
else:
    print("Calculation completed.")
finally:
    print("Finished.")
```
`try` contains risky code; `except` handles a matching error; `else` runs when no exception occurs; `finally` always runs. Catch specific exceptions.

You can raise an exception with `raise ValueError("Invalid amount")`.

## JSON
JSON stores structured text data:
```python
import json
student = {"name": "Asha", "mark": 92}
with open("student.json", "w", encoding="utf-8") as f:
    json.dump(student, f, indent=4)
```
Practice: build a notes app that appends notes to a file and displays saved notes.
