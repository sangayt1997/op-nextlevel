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

### Choosing a type

A value is data; an expression produces a value, such as `2 + 3`. Assignment
connects a name to the result of an expression. The right-hand side is evaluated
first, so `age = age + 1` uses the old age to compute the new one.

| Type | Example | Typical purpose | Can its contents change? |
| --- | --- | --- | --- |
| `int` | `42` | Counts and indexes | No |
| `float` | `3.5` | Approximate measurements | No |
| `bool` | `True` | A yes/no state | No |
| `str` | `"hello"` | Unicode text | No |
| `list` | `[1, 2]` | An ordered, editable collection | Yes |
| `tuple` | `(10, 20)` | A fixed sequence, such as coordinates | No* |
| `dict` | `{"name": "Pema"}` | Look up values by unique keys | Yes |
| `set` | `{"red", "blue"}` | Unique items and membership checks | Yes |
| `NoneType` | `None` | An absent value | No |

*An immutable tuple can contain a mutable list; the tuple's references stay fixed,
but that list can still change. Dictionaries preserve insertion order; sets do not
provide positional indexing. `{}` creates an empty dictionary; use `set()` for an
empty set. Later topics explain lists; learn dictionaries, tuples, and sets next
when you need their different lookup and storage behavior.

### Names and conversions

Use descriptive `snake_case` names such as `student_count`. Names cannot start
with a digit or be keywords such as `class`. Avoid names like `list`, `str`, or
`input`: assigning them hides useful built-ins. `MAX_ATTEMPTS` is a conventional
constant name, but Python does not prevent reassignment.

```python
text_count = "12"              # Text containing digits is still a string.
count = int(text_count)        # Convert a valid integer string to an integer.
print(count + 3)               # 15
print(str(count) + " students")  # 12 students
print(float("2.5"))            # 2.5
print(bool("False"))           # True: any nonempty string is truthy.
```

`input()` always returns a string. Convert numeric input before doing arithmetic.
`int("twelve")` raises `ValueError`; `"12" + 3` raises `TypeError`.
`int(3.9)` truncates toward zero; it does not round. The
[development essentials guide](development-essentials.md) shows how to handle
invalid input. Never use `eval()` to convert user input.

### Assignment is not copying

A name can be rebound to another value, even one of a different type. Keep each
name's purpose and type consistent so code stays understandable. Rebinding a name
and mutating a shared object are different operations:

```python
original = ["read"]
other_name = original          # Both names refer to the same list.
other_name.append("practice")  # Mutates that shared list.
print(original)                # ['read', 'practice']

other_name = ["rest"]          # Rebind only other_name to a new list.
print(original)                # ['read', 'practice']
```

### Type hints

`age: int = 20` documents an expected type. Hints help editors and static type
checkers, but do not automatically validate values at runtime. You can start
without hints and add them as your functions become reusable.

### Practice

Convert `"7"` into a number, add `5`, and print `12`. Then explain why
`"7" + "5"` produces `"75"` instead.

### Reference

[Built-in types](https://docs.python.org/3.14/library/stdtypes.html).

[Back to contents](README.md)
