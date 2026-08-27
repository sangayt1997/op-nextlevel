"""
Topic: Greedy Interval Scheduling

Goal: Select the largest possible subset of non-overlapping half-open intervals `[start, end)`.
Return selected intervals in chronological order. An interval may begin when another ends.

Suggested API: max_non_overlapping(intervals: list[tuple[int, int]]) -> list[tuple[int, int]]
Requirements: validate start <= end and document treatment of zero-length intervals.
Complexity target: O(n log n) time for sorting and O(n) returned output.
Verification cases: [(1,3),(2,5),(4,7),(6,9),(8,10)] -> [(1,3),(4,7),(8,10)];
[] -> []; [(1,2),(2,3)] -> both intervals.
"""
