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

[Back to contents](README.md)
