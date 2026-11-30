# 4. Strings and Collections

A string is an immutable sequence of characters.
```python
message = "Learn Python"
print(message[0], message[0:5])
print(message.lower(), message.replace("Python", "coding"))
```
Indexes start at zero; the slice stop position is excluded. Useful methods include `strip`, `split`, `join`, `upper`, `lower` and `replace`.

## Collections
- **List:** ordered, mutable, duplicates allowed. Methods include `append`, `extend`, `insert`, `remove`, `pop` and `sort`.
- **Tuple:** ordered and immutable.
- **Set:** stores unique hashable values; supports union `|`, intersection `&` and difference `-`.
- **Dictionary:** key-value pairs; keys are unique and hashable.

```python
marks = [80, 90, 75]
student = {"name": "Asha", "mark": 92}
print(student.get("email", "Not provided"))
```

## Comprehensions
```python
squares = [n ** 2 for n in range(1, 6)]
evens = [n for n in range(10) if n % 2 == 0]
```
Practice: find the min, max and average of marks; count marks above 75; remove duplicates while preserving order.
