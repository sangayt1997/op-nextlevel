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

### Following a branch step by step

In the temperature example, Python first checks `18 < 10`, which is false. It
then checks `18 < 20`, which is true, prints the sweater message, and skips `else`.
A colon starts each branch's body; four spaces group its statements. Code after
the chain at the original indentation runs regardless of the selected branch.

Use one `if`/`elif`/`else` chain for mutually exclusive choices. Use separate `if`
statements when several independent actions may all need to run.

### Truthiness and absent values

Conditions can use more than explicit comparisons. `False`, `None`, numeric zero,
and empty strings or collections are falsey. Nonempty strings such as `"False"`
and `"0"` are truthy. Most other objects are truthy unless their type defines
otherwise. Truthiness means “how a value behaves in a condition.”

```python
name = "   "
if name.strip():              # Whitespace alone becomes an empty string.
    print("Name provided")
else:
    print("Please enter a name")

score = 0
if score is not None:         # Zero is a valid score, not missing data.
    print("Recorded:", score)  # Recorded: 0

age = 18
if 13 <= age < 20:            # Chained comparison: both bounds must hold.
    print("Teenager")
```

### Combining checks safely

```python
values = []
if values and values[0] > 0:  # Short-circuiting avoids indexing an empty list.
    print("Positive first value")

role = "editor"
if role in ("admin", "editor"):  # Tuple of allowed role strings.
    print("Editing permitted")

is_member = False
price = 8 if is_member else 10  # A conditional expression produces one value.
print(price)                    # 10
```

`role == "admin" or "editor"` is a bug: the nonempty string `"editor"` makes the
condition truthy regardless of `role`. Repeat the comparison or use membership.
Avoid deeply nested conditional expressions; ordinary branches are easier to debug.
Real permission checks also need a trusted source for the user's role.

### Checking boundaries

For a rule such as `temperature < 20`, try values just below, equal to, and just
above 20. Also try missing or empty values where your program accepts them. A
branch that works for one example may still mishandle a boundary.

Python also has `match`/`case` for structural pattern matching. Learn it after
ordinary branching; it is useful for matching shapes of data, not required for
these examples.

### Practice

Choose a ticket price: under 5 is free, ages 5 through 17 cost 5, and adults cost
10. Check ages 4, 5, 17, and 18. Expected prices: 0, 5, 5, and 10.

### References

[Branching](https://docs.python.org/3.14/tutorial/controlflow.html#if-statements)
and [truth value testing](https://docs.python.org/3.14/library/stdtypes.html#truth-value-testing).

[Back to contents](README.md)
