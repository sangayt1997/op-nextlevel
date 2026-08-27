"""
Problem: Merge Intervals
Given closed intervals `[start, end]`, merge every pair that overlaps or touches and return a
non-overlapping list sorted by start.

Target API: merge_intervals(intervals: list[list[int]]) -> list[list[int]]
Constraints: 1 <= len(intervals) <= 100_000; -10^9 <= start <= end <= 10^9.

Test cases:
1. [[1,3],[2,6],[8,10],[15,18]] -> [[1,6],[8,10],[15,18]]
2. [[1,4],[4,5]] -> [[1,5]]
3. [[1,4],[0,2],[3,5]] -> [[0,5]]
4. [[7,7]] -> [[7,7]]
"""
