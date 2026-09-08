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

[Back to contents](README.md)
