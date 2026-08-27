"""
Topic: Merge Sort

Goal: Sort values by recursively dividing the input, sorting both halves, and merging them. Make
the implementation stable: equal elements must retain their original relative order.

Suggested API: merge_sort(values: list[int]) -> list[int]
Requirements: clearly choose whether the input is mutated; support empty and duplicate inputs.
Complexity target: O(n log n) time and O(n) auxiliary space.
Verification cases: [] -> []; [1] -> [1]; [4,1,3,2] -> [1,2,3,4];
[3,-1,3,0] -> [-1,0,3,3].
"""
