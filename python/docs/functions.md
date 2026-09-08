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

[Back to contents](README.md)
