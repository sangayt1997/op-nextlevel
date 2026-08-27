"""
Topic: Quick Sort

Goal: Sort values around selected pivots, placing smaller and larger elements into their correct
partitions. Handle duplicate-heavy and already sorted inputs without incorrect recursion bounds.

Suggested API: quick_sort(values: list[int]) -> None
Requirement: sort the supplied list in place and document the pivot strategy.
Complexity target: O(n log n) average time, O(n^2) worst case, O(log n) average stack space.
Verification cases: [] -> []; [2] -> [2]; [5,1,4,2,8] -> [1,2,4,5,8];
[3,3,1,3] -> [1,3,3,3].
"""
