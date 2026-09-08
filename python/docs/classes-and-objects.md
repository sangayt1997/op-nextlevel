## Classes and Objects

**Definition:** A class defines a kind of object by grouping data (attributes)
with behavior (methods). An object is an individual instance of a class.
`__init__` initializes an instance's attributes, and `self` refers to the instance
whose method is being called.

**Real-World Example:** A library has many books. Each book has its own title and
borrowing status, but all books follow the same checkout behavior.

**Code Snippet:**

```python
class Book:
    def __init__(self, title):
        self.title = title           # Each object stores its own title.
        self.is_borrowed = False     # New books start as available.

    def borrow(self):
        if self.is_borrowed:
            return f"{self.title} is already borrowed."
        self.is_borrowed = True      # Update this object's state.
        return f"You borrowed {self.title}."


first_book = Book("Python Basics")   # Create one instance.
second_book = Book("Mountain Tales") # Create a separate instance.
print(first_book.borrow())           # You borrowed Python Basics.
print(first_book.borrow())           # Python Basics is already borrowed.
print(second_book.is_borrowed)        # False: its state is independent.
```

**When to Use:**

- Model things that have both data and behavior, such as books or game characters.
- Create multiple objects with the same structure but independent state.
- Keep related operations and the data they act on together.

[Back to contents](README.md)
