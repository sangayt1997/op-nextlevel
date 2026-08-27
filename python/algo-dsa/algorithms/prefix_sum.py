"""
Topic: Prefix Sums

Goal: Build a range-sum object from an immutable integer list. `range_sum(left, right)` returns
the inclusive sum from `left` through `right` in constant time.

Suggested API: class PrefixSum with __init__(values) and range_sum(left, right) -> int
Requirements: validate `0 <= left <= right < len(values)` and define the raised exception.
Complexity target: O(n) construction time and space; O(1) per range query.
Verification cases for [-2,0,3,-5,2,-1]: range_sum(0,2) -> 1;
range_sum(2,5) -> -1; range_sum(0,5) -> -3.
"""
