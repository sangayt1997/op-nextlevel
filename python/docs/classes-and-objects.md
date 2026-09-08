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

### Walking through an instance

`Book("Python Basics")` creates a new instance and calls `__init__` to initialize
it. The supplied title becomes that instance's `title` attribute. Calling
`first_book.borrow()` passes `first_book` as `self` automatically. A method is a
function associated with a class; it uses `self` to access the current instance.
`__init__` should not return a custom value.

Functions from the previous lesson work with inputs and outputs. A class becomes
useful when several related operations need to keep working with the same state.
You do not need a class for every calculation or small script.

### Instance attributes versus class attributes

Attributes assigned on `self` belong to that instance. Attributes assigned in the
class body belong to the class and can be shared. A mutable class attribute, such
as a list of borrowed titles, can accidentally mix data from different instances.
Create per-instance lists in `__init__`:

```python
class ReadingList:
    category = "personal"  # Shared class attribute; same default for all instances.

    def __init__(self, owner: str) -> None:
        self.owner = owner
        self.titles: list[str] = []  # New list for every instance.

    def add(self, title: str) -> None:
        """Add a nonblank title to this reader's list."""
        if not title.strip():
            raise ValueError("Title must not be blank")
        self.titles.append(title.strip())

    def __str__(self) -> str:
        return f"{self.owner}: {len(self.titles)} books"


pema = ReadingList("Pema")
sonam = ReadingList("Sonam")
pema.add("Python Basics")
print(pema)          # Pema: 1 books
print(sonam.titles)  # []: independent state.
```

`-> None` documents a method that does not return a useful result. `raise` reports
invalid data by creating an exception; the [development guide](development-essentials.md)
shows how callers can handle one. `__str__` is a special method used by `str()` and
`print()` to provide readable text for an object.

### Public interfaces and simple design

Use `PascalCase` for classes and `snake_case` for methods and attributes. A leading
underscore, such as `_balance`, signals an internal implementation detail by
convention; it does not enforce privacy. Methods should express meaningful actions
and keep state valid. Type hints are documentation, not runtime enforcement.

Inheritance lets one class extend another; composition means one object holds
other objects. Learn these after you can create and use independent instances.
Begin with a small class and clear methods rather than a hierarchy of parent classes.

### Optional next step: data classes

For objects mainly storing named fields, `dataclasses` can generate initialization
and a helpful representation. A decorator, the line beginning with `@`, applies
behavior to the class defined below it.

```python
from dataclasses import dataclass, field


@dataclass
class Learner:
    name: str
    topics: list[str] = field(default_factory=list)  # Fresh list per instance.


learner = Learner("Pema")
learner.topics.append("functions")
print(learner.name)    # Pema
print(learner.topics)  # ['functions']
```

Treat this as a later convenience once explicit `__init__` methods make sense.
A data class does not automatically validate the annotated types.

### Practice

Add a `return_book()` method to the original `Book` class. Borrow and return one
book, then verify its `is_borrowed` is `False` and another book remains unchanged.
Decide what should happen when a book is returned twice, and document that behavior.

### References

[Classes](https://docs.python.org/3.14/tutorial/classes.html) and
[data classes](https://docs.python.org/3.14/library/dataclasses.html).

[Back to contents](README.md)
