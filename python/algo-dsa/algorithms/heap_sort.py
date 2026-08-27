"""
Topic: Heap Sort

Goal: Build a max heap, repeatedly move its maximum to the unsorted suffix, and restore the heap
property until the list is sorted.

Suggested API: heap_sort(values: list[int]) -> None
Requirement: sort in place without calling `sorted()` or `list.sort()`.
Complexity target: O(n log n) time and O(1) auxiliary space.
Verification cases: [] -> []; [7] -> [7]; [4,10,3,5,1] -> [1,3,4,5,10];
[0,-2,0,9] -> [-2,0,0,9].
"""
