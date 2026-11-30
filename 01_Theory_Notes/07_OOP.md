# 7. Object-Oriented Programming

OOP organizes code around objects combining data and behaviour.

## Class and object
A class is a blueprint; an object is an instance.
```python
class Student:
    def __init__(self, name, mark):
        self.name = name
        self.mark = mark

    def display(self):
        print(f"{self.name}: {self.mark}")

student = Student("Asha", 92)
student.display()
```
`__init__` initializes an object; `self` refers to the current instance.

## Four commonly taught OOP ideas
- **Encapsulation:** group data and related methods; `_name` is a convention for an implementation detail.
- **Inheritance:** a child class can reuse or extend a parent class.
- **Polymorphism:** different object types can respond to a common operation.
- **Abstraction:** expose essential operations while hiding implementation details.

Use `super()` to call parent-class methods. Class attributes are shared through the class; instance attributes belong to each object. Composition means one object contains or uses another object and can be preferable to deep inheritance.

Practice: create a `BankAccount` class with deposit, withdraw and balance methods. Reject negative values and withdrawals above the balance.
