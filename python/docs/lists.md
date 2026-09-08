## Lists

**Definition:** A list stores an ordered collection of items in square brackets.
Lists are mutable, meaning you can add, remove, or replace items. Positions, called
indexes, start at `0`, and duplicate items are allowed.

**Real-World Example:** A shopping list keeps items in order and changes as you
remember something new or buy something already listed.

**Code Snippet:**

```python
shopping = ["rice", "milk", "eggs"]
shopping.append("apples")  # Add an item to the end.
shopping[1] = "oat milk"   # Replace the second item (index 1).
shopping.remove("eggs")    # Remove the first matching item.

print(shopping[0])  # Displays: rice
print(len(shopping))  # Displays: 3
print(shopping)  # Displays: ['rice', 'oat milk', 'apples']
```

**When to Use:**

- Keep a collection of tasks, names, scores, or products.
- Add or remove items as a program runs.
- Access items by position or process them in order.

### Accessing and slicing

For a list with three items, valid forward indexes are `0`, `1`, and `2`.
Negative indexes count from the end: `-1` means the last item. An invalid single
index raises `IndexError`; slices tolerate boundaries beyond the list's length.

```python
scores = [70, 85, 90, 100]
print(scores[-1])     # 100
print(scores[1:3])    # [85, 90]: stop index 3 is excluded.
print(scores[:2])     # [70, 85]: first two items.
print(scores[::2])    # [70, 90]: take every second item.
print(85 in scores)   # True: membership test.
```

### Common methods

A method is an operation accessed through an object, such as `scores.append(95)`.

| Operation | Effect | Return value |
| --- | --- | --- |
| `items.append(x)` | Add one object at the end | `None` |
| `items.extend(values)` | Add each item from another iterable | `None` |
| `items.insert(i, x)` | Insert before index `i` | `None` |
| `items.remove(x)` | Remove first equal value; missing value raises `ValueError` | `None` |
| `items.pop()` | Remove last item; empty list raises `IndexError` | Removed item |
| `items.sort()` | Sort the existing list | `None` |
| `sorted(items)` | Create a sorted list, preserving the original | New list |
| `items.copy()` | Make a shallow copy | New list |

Do not write `items = items.append(x)` or `items = items.sort()`: that replaces
your list variable with `None`. Sorting requires values that support comparison;
mixing integers and strings generally fails.

### Copies and shared contents

```python
original = [3, 1, 2]
copy = original.copy()  # Independent outer list.
copy.append(4)
print(original)        # [3, 1, 2]
print(sorted(original))  # [1, 2, 3]
print(original)        # [3, 1, 2]: sorted() did not change it.

rows = [[1], [2]]
shallow = rows.copy()
shallow[0].append(9)    # Inner lists are still shared in a shallow copy.
print(rows)            # [[1, 9], [2]]
```

Avoid building nested mutable lists with `[[]] * 3`: all three positions reference
the same inner list. After learning loops, use `[[] for _ in range(3)]` to create
three independent lists. Deep copying is a separate tool for situations where
nested objects must also be independent; it is not needed for every copy.

### Development habits

Keep a list's items conceptually consistent, such as all product names. Use
`if items:` before accessing `items[0]` when an empty list is possible. Prefer
building a new filtered list over removing items while looping over the original.
Access by index is fast; searching with `in` may inspect every element. For frequent
unique-item lookups, consider a set once you have learned it.

### Practice

Start with `[30, 10, 20]`. Create a sorted copy, remove its final item with `pop()`,
and print both lists. Expected: original `[30, 10, 20]`, copy `[10, 20]`.

### Reference

[Lists and data structures](https://docs.python.org/3.14/tutorial/datastructures.html).

[Back to contents](README.md)
