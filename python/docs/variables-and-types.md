## Variables and Types

**Definition:** A variable is a name that refers to a value. A type describes what
kind of value it is and what operations it supports. Common types include `str`
(text), `int` (whole numbers), `float` (decimal numbers), and `bool` (`True` or
`False`). `None` represents the absence of a value. Python determines a value's
type automatically; you do not need to declare it when assigning a variable.

**Real-World Example:** A student record has labeled fields: a name is text, an
age is a whole number, and an enrollment status is true or false.

**Code Snippet:**

```python
name = "Pema"          # str: text
age = 20               # int: a whole number
height_m = 1.65         # float: a decimal number
is_enrolled = True     # bool: a yes/no value
middle_name = None     # No middle name has been recorded.

age = age + 1          # Update the value referred to by age.
print(name, age, height_m, is_enrolled, middle_name)
print(type(age).__name__)  # Displays: int
```

**When to Use:**

- Store input, settings, and calculation results for later use.
- Give meaningful names to values instead of repeating them.
- Represent different kinds of information with suitable types.

[Back to contents](README.md)
