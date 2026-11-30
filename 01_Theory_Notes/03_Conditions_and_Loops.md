# 3. Conditions and Loops

Use `if`, `elif` and `else` to make decisions:
```python
mark = 78
if mark >= 90:
    grade = "A"
elif mark >= 75:
    grade = "B"
else:
    grade = "Needs improvement"
print(grade)
```
A colon begins a block; indentation defines the block.

## Loops
A `for` loop iterates over an iterable:
```python
for number in range(1, 6):
    print(number)
```
The stop value of `range()` is excluded.

A `while` loop repeats while its condition is true:
```python
count = 1
while count <= 3:
    print(count)
    count += 1
```
Ensure the condition can become false.

- `break` exits the nearest loop.
- `continue` skips to the next iteration.
- `pass` is a placeholder.

`enumerate()` gives an index and item; `zip()` iterates over sequences together.

Practice: print even numbers from 1–50, sum 1 to n, create a multiplication table, and count digits.
