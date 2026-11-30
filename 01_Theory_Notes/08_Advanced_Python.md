# 8. Advanced Python

## Iterables and iterators
An iterable can provide an iterator. An iterator returns one item at a time using `next()` and signals completion with `StopIteration`.
```python
items = iter([10, 20, 30])
print(next(items))
```

## Generators
A generator uses `yield` to produce values lazily:
```python
def count_up_to(limit):
    for number in range(1, limit + 1):
        yield number
```
Generators can reduce memory use for large sequences.

## Decorators
A decorator wraps a function to add behaviour:
```python
def announce(func):
    def wrapper():
        print("Starting")
        result = func()
        print("Finished")
        return result
    return wrapper

@announce
def greet():
    print("Hello")
```
For reusable production decorators, learn `functools.wraps` and how to pass arbitrary arguments.

## Other useful concepts
- Context managers manage setup and cleanup with `with`.
- `map`, `filter` and `sorted` operate on iterables; comprehensions are often clearer for simple transformations.
- A shallow copy may share nested objects; a deep copy recursively copies them.
- Type hints document expected types but are not automatically enforced at runtime.

## Virtual environments
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install requests
python -m pip freeze > requirements.txt
```
A virtual environment isolates project dependencies. Use `pathlib` for paths and `logging` for application logs. Practice: create a generator, a decorator and a small virtual environment.
