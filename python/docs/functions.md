## Functions

**Definition:** A function is a reusable block of code defined with `def`. It can
receive inputs through named parameters and send a result back with `return`.
The actual values supplied when calling a function are called arguments. A function
that finishes without returning a value explicitly returns `None`.

**Real-World Example:** A recipe is reusable: you supply ingredients, follow the
same steps, and receive a finished dish. A function similarly turns inputs into a
result.

**Code Snippet:**

```python
def calculate_total(unit_price, quantity):
    # Parameters let the same calculation work with different inputs.
    return unit_price * quantity


notebook_total = calculate_total(5, 3)  # Arguments: 5 and 3
pen_total = calculate_total(2, 4)       # Reuse the function with new inputs.
print(notebook_total)  # 15: return makes this value available to the caller.
print(pen_total)       # 8
```

**When to Use:**

- Reuse logic without copying the same code.
- Divide a larger program into smaller, named tasks.
- Make calculations and transformations easier to test separately.

### Definition, call, and result

Executing `def` creates a function; its body runs only when called. In the first
example, `calculate_total(5, 3)` binds `unit_price` to 5 and `quantity` to 3.
`return` ends that call and passes 15 back to the caller. `print()` displays a
value but does not return that displayed value to your code.

### Defaults, keyword arguments, and documentation

```python
def greet(name: str, greeting: str = "Hello") -> str:
    """Return a greeting for one person."""
    return f"{greeting}, {name}!"


message = greet("Pema")              # Uses the default greeting.
print(message)                       # Hello, Pema!
print(greet(name="Sonam", greeting="Hi"))  # Hi, Sonam!
```

A default makes an argument optional. Keyword arguments identify parameters by
name and make calls easier to read. Put ordinary positional arguments before
keyword arguments. The first string inside the body is a docstring, available
through `help(greet)`. `: str` and `-> str` are type hints for inputs and output;
Python does not enforce them automatically.

### Local scope and mutation

Parameters and names assigned inside a function are normally local to that call.
Return results explicitly instead of changing global variables. Passed objects
are not automatically copied: mutating a supplied list is visible to the caller,
while assigning a new object to the parameter changes only that local binding.

```python
def with_task(tasks: list[str], task: str) -> list[str]:
    """Return a new task list without changing the caller's list."""
    return tasks + [task]


original = ["read"]
updated = with_task(original, "practice")
print(original)  # ['read']
print(updated)   # ['read', 'practice']
```

### Avoid mutable default arguments

Defaults are evaluated when the function is defined, not for every call. A default
such as `tasks=[]` can accidentally share one list between calls. Use `None` and
create the list inside the function instead:

```python
def add_task(task: str, tasks: list[str] | None = None) -> list[str]:
    """Append a task; create a fresh list when none is supplied."""
    if tasks is None:
        tasks = []
    tasks.append(task)  # Intentionally mutates an explicitly supplied list.
    return tasks


print(add_task("read"))      # ['read']
print(add_task("practice"))  # ['practice']: a separate default list.
```

`list[str] | None` means a list of strings or `None`. It describes the accepted
values but does not itself check them.

### Development habits

Choose action names such as `calculate_total`, keep one clear responsibility per
function, and separate calculations from input/output. Test normal, empty, and
boundary cases. A missing `return` can silently produce `None`; verify every path
that is supposed to return a result. Raise an appropriate exception for invalid
inputs; see [development essentials](development-essentials.md).

Later, learn keyword-only parameters (`*`), positional-only parameters (`/`), and
variable arguments (`*args` and `**kwargs`) when an API needs them. Simple explicit
parameters are enough for most beginner functions.

### Practice

Write `is_even(number)` to return a boolean, without printing inside it. Check
`is_even(4)` is `True`, `is_even(3)` is `False`, and `is_even(0)` is `True`.

### Reference

[Defining functions](https://docs.python.org/3.14/tutorial/controlflow.html#defining-functions).

[Back to contents](README.md)
