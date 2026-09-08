## String Formatting

**Definition:** String formatting inserts values into text and controls how they
appear. An f-string starts with `f` before the opening quote and places variables
or expressions inside `{}`. Format specifications, such as `:.2f`, control display;
`:.2f` shows a number with two digits after the decimal point.

**Real-World Example:** A receipt follows a standard layout but fills in a
different product, quantity, and total for each purchase.

**Code Snippet:**

```python
product = "Notebook"
quantity = 3
unit_price = 2.5
total = quantity * unit_price

print(f"Item: {product}")                  # Item: Notebook
print(f"Quantity: {quantity}")            # Quantity: 3
print(f"Total: ${total:.2f}")              # Total: $7.50
```

**When to Use:**

- Build readable messages using variables.
- Display numbers with consistent decimal places.
- Produce reports, receipts, and status messages.

### Reading an f-string

In `f"Total: {total:.2f}"`, the `f` enables interpolation, `{total}` selects a
value, and `:.2f` requests fixed-point display with two decimal places. Python
creates a new string; the number stored in `total` stays the same. Calculate
complicated expressions beforehand so the message is easy to read.

```python
name = "Pema"
score = 0.875
population = 1234567
print(f"Hello, {name}!")       # Hello, Pema!
print(f"Score: {score:.1%}")   # Score: 87.5%
print(f"People: {population:,}")  # People: 1,234,567
print(f"{'Item':<10}|{'Qty':>3}")  # Left/right align within minimum widths.
print(f"Literal braces: {{ok}}")  # Literal braces: {ok}
print(f"{name=}")             # name='Pema': useful for temporary debugging.
```

The colon introduces a format specification. `<` aligns left, `>` aligns right,
and the number gives a minimum width; long text is not automatically truncated.
The `%` format multiplies by 100 for display. Currency symbols in these examples
are literal text; this is not automatic locale-aware currency formatting.

### Other forms you will encounter

Older code may use `"Hello, {}".format(name)` or `"Hello, %s" % name`.
Understand these when reading existing projects; f-strings are a straightforward
choice for ordinary messages. `print("Count:", 3)` also works when all you need
is terminal output, without constructing a reusable message yourself.

### Common mistakes and development habits

- Without the leading `f`, braces are printed literally.
- `:.2f` expects a numeric value; convert numeric text before formatting it.
- Do not join a string and integer with `+`; use an f-string or `str()`.
- Rounding for display does not make a float suitable for exact accounting.
- Do not build SQL queries by inserting user input into f-strings. Use your
  database driver's parameter binding. Formatting text does not escape it safely
  for SQL, shell commands, or HTML.
- Avoid printing passwords or tokens while debugging. In larger applications,
  learn the standard `logging` module for messages with levels and destinations.

### Practice

Format `0.625` as `62.5%` and `12` as `12.00`. Explain why the resulting formatted
values are strings, even though the originals are numbers.

### Reference

[Formatted output](https://docs.python.org/3.14/tutorial/inputoutput.html#fancier-output-formatting).

[Back to contents](README.md)
