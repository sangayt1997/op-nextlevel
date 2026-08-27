"""
Topic: Dynamic Programming with Memoization

Goal: Compute the nth Fibonacci number with top-down recursion and a cache so overlapping
subproblems are evaluated once. Use F(0)=0 and F(1)=1.

Suggested API: fibonacci_memo(n: int) -> int
Requirements: reject negative n; do not delegate to a bottom-up loop.
Complexity target: O(n) time and O(n) cache/recursion space.
Verification cases: 0 -> 0; 1 -> 1; 2 -> 1; 10 -> 55; 30 -> 832040.
"""
