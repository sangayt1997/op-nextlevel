"""
Topic: Two Pointers

Goal: In an ascending integer list, find two distinct values whose sum equals a target. Return
their indices or `None`. Move pointers based on how the current sum compares with the target.

Suggested API: pair_sum_sorted(values: list[int], target: int) -> tuple[int, int] | None
Precondition: `values` is sorted in non-decreasing order.
Complexity target: O(n) time and O(1) auxiliary space.
Verification cases: ([1,2,4,6,10], 8) -> (1,3); ([1,2], 5) -> None;
([-5,-2,3,9], 4) -> (0,3); ([], 0) -> None.
"""
