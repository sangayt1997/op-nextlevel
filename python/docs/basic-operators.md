## Basic Operators

**Definition:** Operators perform actions on values. Arithmetic operators include
`+`, `-`, `*`, `/` (division), `//` (floor division), `%` (remainder), and `**`
(exponentiation). Floor division rounds the quotient down, including for negative
numbers. Comparison operators such as `==`, `!=`, `<`, and `>=` produce booleans.
Logical operators `and`, `or`, and `not` combine or negate conditions. Use `=` to
assign a value and `==` to compare values.

**Real-World Example:** When packing snacks for a trip, you calculate the total
cost, divide snacks among people, and check whether your budget is enough.

**Code Snippet:**

```python
snacks = 10
people = 3
price_per_snack = 2
budget = 25

total = snacks * price_per_snack
print(total)                    # 20: multiplication
print(budget - total)           # 5: money remaining
print(snacks / people)          # 3.3333333333333335: regular division
print(snacks // people)         # 3: whole snacks per person
print(snacks % people)          # 1: leftover snack
print(2 ** 3)                   # 8: 2 raised to the power of 3
print(total <= budget and snacks >= people)  # True: both checks pass
```

**When to Use:**

- Calculate totals, differences, averages, and quantities.
- Compare values before choosing an action.
- Combine requirements, such as having enough stock and enough money.
- Split items into groups and find leftovers.

[Back to contents](README.md)
