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

### Order of operations

An operand is a value an operator acts on. In `2 + 3`, both numbers are operands.
For ordinary arithmetic, powers are evaluated before multiplication and division,
which come before addition and subtraction. Use parentheses to make intent clear.

```python
print(2 + 3 * 4)       # 14
print((2 + 3) * 4)     # 20
print(7 / 2)          # 3.5: / produces a float for integer inputs.
print(-7 // 2)        # -4: floor division rounds downward, not toward zero.
print(7 % 2)          # 1: useful for checking whether a number is odd.
print(-2 ** 2)        # -4: power is evaluated before this unary minus.
print((-2) ** 2)      # 4
count = 2
count += 1            # For integers, shorthand for count = count + 1.
print(count)          # 3
```

Division, floor division, and remainder with a zero divisor raise
`ZeroDivisionError`. `^` is bitwise XOR, not exponentiation. Python uses `**` for
powers and does not have a `count++` increment operator.

### Equality, identity, and membership

`==` compares values. `is` asks whether two references point to the exact same
object; use it for `None` checks, not string or number equality. `in` checks
membership. These answer different questions:

```python
first = [1, 2]
second = [1, 2]
print(first == second)  # True: equal contents.
print(first is second)  # False: separate list objects.
print(2 in first)       # True
missing = None
print(missing is None)  # True
```

### Logical operators and short-circuiting

`and` stops at a falsey operand; `or` stops at a truthy operand. They return an
operand, which is not necessarily a boolean. `not` always returns a boolean.
For example, `"" or "Guest"` returns `"Guest"`. The
[conditions lesson](conditions.md) explains truthiness and safe guard expressions.
Use `and` and `or` for ordinary conditions; `&` and `|` are different operators.

### Floating-point precision

Floats approximate many decimal fractions. `0.1 + 0.2 == 0.3` is false because
of representation error. For approximate measurements, use a tolerance:

```python
import math  # Load a module from Python's standard library.

print(math.isclose(0.1 + 0.2, 0.3))  # True
```

Choose tolerances appropriate to your units; comparisons near zero often require
an explicit `abs_tol`. For exact decimal arithmetic, learn `decimal.Decimal` and
construct values from strings, or represent money in integer minor units such as
cents. Formatting a float to two decimals only changes its display.

### Practice

Distribute 17 items among 5 people. Use `//` and `%` to show that each receives
3 items and 2 remain. Check your work with `3 * 5 + 2 == 17`.

### References

[Numeric operations](https://docs.python.org/3.14/library/stdtypes.html#numeric-types-int-float-complex)
and [floating-point arithmetic](https://docs.python.org/3.14/tutorial/floatingpoint.html).

[Back to contents](README.md)
