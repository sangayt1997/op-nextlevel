## Loops

**Definition:** Loops repeat a block of code. A `for` loop processes items in a
sequence or other iterable. A `while` loop repeats while a condition is true.
`range(start, stop)` generates integers from the start up to, but excluding, the
stop. Use `break` to exit a loop early and `continue` to skip to its next iteration.

**Real-World Example:** Checking every item on a packing list is a `for` loop.
Filling a bottle until it is full is like a `while` loop.

**Code Snippet:**

```python
packing_list = ["water", "jacket", "map"]
for item in packing_list:
    print(f"Pack {item}.")  # Repeat once for each list item.

for day in range(1, 4):
    print(f"Trip day {day}")  # Visits 1, 2, and 3; excludes 4.

bottles_to_fill = 2
while bottles_to_fill > 0:
    print("Fill one bottle.")
    bottles_to_fill -= 1  # Move toward stopping so the loop eventually ends.
```

**When to Use:**

- Process every item in a collection.
- Repeat a task a known number of times.
- Continue working until a condition changes.

[Back to contents](README.md)
