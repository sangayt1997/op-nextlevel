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

### Choosing a loop

An iterable supplies items one at a time; lists, strings, and ranges are examples.
An iteration is one pass through a loop body. Use `for` when you have items to
process, and `while` when repetition depends on a changing condition. An empty
iterable causes zero passes; a false initial `while` condition does the same.

`range(3)` supplies `0, 1, 2`. `range(2, 7, 2)` supplies `2, 4, 6`.
`range(3, 0, -1)` supplies `3, 2, 1`. The stop is always excluded and the step must
not be zero. A range stores its bounds rather than building a list of all numbers.

### Counters, totals, and indexes

```python
scores = [10, 20, 30]
total = 0                     # Initialize before the loop, not inside it.
for position, score in enumerate(scores, start=1):
    total += score            # Keep the running total between iterations.
    print(f"Score {position}: {score}")
print(total)                  # 60
print(sum(scores))            # 60: a built-in for this common operation.
```

`enumerate()` supplies an index/count and a value together. The two loop names
unpack each pair. Prefer iterating over items directly when an index is unnecessary.
Use `zip(names, scores)` to pair two collections; it normally stops at the shorter
one. `zip(names, scores, strict=True)` raises `ValueError` if lengths differ, which
is useful when a mismatch indicates bad data.

### Skipping and stopping

```python
readings = [3, -1, 5, 0, 8]
for reading in readings:
    if reading < 0:
        continue              # Skip this invalid reading.
    if reading == 0:
        break                 # Stop at the end marker.
    print(reading)            # Prints 3, then 5; never reaches 8.
```

`break` exits only the nearest enclosing loop. `continue` skips the remainder of
that iteration. `pass` does nothing; it neither skips nor ends a loop. An optional
loop `else` runs when the loop finishes normally without `break`, including when
there are no items. Leave loop `else` for later if it makes your first loops harder
to follow.

### Building a list with a comprehension

```python
numbers = [1, 2, 3, 4]
squares = [number ** 2 for number in numbers if number % 2 == 0]
print(squares)  # [4, 16]: square each even number.
```

Read this as “produce `number ** 2` for each number that passes the condition.”
Use comprehensions for short transformations, and ordinary loops for several steps
or actions like printing. Avoid changing the size of the list you are iterating.

### Common mistakes

- Resetting a running total inside the loop loses earlier work.
- Forgetting to update a `while` condition can create an infinite loop; Ctrl+C
  normally interrupts a running terminal program.
- Putting `continue` before a counter update can also prevent a loop from ending.
- Nested loops repeat the inner work for every outer item; large inputs can make
  this expensive. Start with clear code, then measure before optimizing.

### Practice

Sum only positive values in `[4, -2, 0, 7]` using a loop. Expected total: `11`.
Check that an empty input list produces `0`.

### Reference

[Iteration tools](https://docs.python.org/3.14/tutorial/controlflow.html#for-statements).

[Back to contents](README.md)
