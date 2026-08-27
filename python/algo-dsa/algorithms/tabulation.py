"""
Topic: Dynamic Programming with Tabulation

Goal: Compute the nth Fibonacci number bottom-up, starting from known base states. Then reduce the
table to the minimum state needed for the next transition.

Suggested API: fibonacci_tabulated(n: int) -> int
Requirements: use F(0)=0 and F(1)=1; reject negative n; do not use recursion.
Complexity target: O(n) time and O(1) auxiliary space after optimization.
Verification cases: 0 -> 0; 1 -> 1; 2 -> 1; 10 -> 55; 30 -> 832040.
"""
