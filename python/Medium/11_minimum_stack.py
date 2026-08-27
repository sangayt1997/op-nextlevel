"""
Problem: Minimum Stack
Design `MinStack` with `push(value)`, `pop()`, `top()`, and `get_min()`. Every operation must run
in O(1) time. `pop`, `top`, and `get_min` are called only when the stack is non-empty.

Target API: class MinStack
Constraints: at most 100_000 operations; -2^31 <= value <= 2^31-1.

Test cases:
1. push(-2), push(0), push(-3), get_min() -> -3; pop(); top() -> 0; get_min() -> -2
2. push(2), push(2), get_min() -> 2; pop(); get_min() -> 2
3. push(5), push(1), push(3), get_min() -> 1; pop(); top() -> 1
"""
