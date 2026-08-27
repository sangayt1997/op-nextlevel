"""
Topic: Binary Search

Goal: Search an ascending sequence by repeatedly discarding half of the remaining range. Return
the target index or -1. Decide and document whether duplicates return any match or the first match.

Suggested API: binary_search(values: list[int], target: int) -> int
Precondition: `values` is sorted in non-decreasing order.
Complexity target: O(log n) time and O(1) space for the iterative version.
Verification cases: ([], 1) -> -1; ([5], 5) -> 0; ([-3,0,4,9], 4) -> 2;
([-3,0,4,9], 8) -> -1.
"""
