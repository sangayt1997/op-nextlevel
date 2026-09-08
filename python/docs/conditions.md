## Conditions

**Definition:** Conditions let a program choose what to do. An `if` block runs
when its condition is true. Optional `elif` blocks check alternatives, and an
optional `else` block handles the remaining case. Only the first matching branch
runs. Indentation marks the statements belonging to each block.

**Real-World Example:** You choose clothing based on the temperature: a coat for
cold weather, a sweater for mild weather, or a T-shirt for warm weather.

**Code Snippet:**

```python
temperature = 18

if temperature < 10:
    print("Wear a coat.")       # Runs below 10 degrees.
elif temperature < 20:
    print("Wear a sweater.")    # Runs from 10 up to, but not including, 20.
else:
    print("Wear a T-shirt.")    # Runs at 20 degrees or above.
```

**When to Use:**

- Validate input and respond to missing or invalid values.
- Select an action based on a score, setting, or other value.
- Handle different cases without running every possible action.

[Back to contents](README.md)
