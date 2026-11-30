# 9. APIs, SQLite, Testing and Clean Code

An API allows programs to communicate. Common HTTP methods: `GET` retrieves, `POST` submits/creates, `PUT` or `PATCH` updates, and `DELETE` removes. Status codes: 2xx success, 4xx client issue, 5xx server issue.

Many APIs exchange JSON. The third-party `requests` package can make HTTP calls:
```python
import requests
response = requests.get("https://api.github.com", timeout=10)
response.raise_for_status()
print(response.json())
```
Install it inside a virtual environment with `python -m pip install requests`. Do not commit API keys or passwords; use environment variables or a secrets manager.

## SQLite
Python includes `sqlite3`:
```python
import sqlite3
with sqlite3.connect("school.db") as connection:
    connection.execute(
        "CREATE TABLE IF NOT EXISTS students "
        "(id INTEGER PRIMARY KEY, name TEXT NOT NULL)"
    )
    connection.execute(
        "INSERT INTO students (name) VALUES (?)", ("Asha",)
    )
    print(connection.execute("SELECT * FROM students").fetchall())
```
Use SQL placeholders (`?`) for values; do not concatenate untrusted input into SQL.

## Testing
The standard library includes `unittest`:
```python
import unittest

def add(a, b):
    return a + b

class TestAdd(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)

if __name__ == "__main__":
    unittest.main()
```
Debug by reading the traceback, locating the failing line, inspecting values and reproducing with a small input. Clean code uses clear names, small functions, validation, specific exception handling and tests.
