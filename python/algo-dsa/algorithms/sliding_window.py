"""
Topic: Sliding Window

Goal: Return the greatest sum among all contiguous subarrays of exactly width `k`. Maintain the
next window incrementally instead of recomputing each sum.

Suggested API: max_fixed_window_sum(values: list[int], k: int) -> int
Precondition: 1 <= k <= len(values); raise `ValueError` otherwise.
Complexity target: O(n) time and O(1) auxiliary space.
Verification cases: ([2,1,5,1,3,2], 3) -> 9; ([-4,-2,-7], 2) -> -6;
([8], 1) -> 8.
"""
