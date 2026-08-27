"""
Problem: Median of Two Sorted Arrays
Given two ascending integer arrays, return the median of all their values combined without fully
merging them. The required running time is O(log(min(m, n))). At least one array is non-empty.

Target API: median_two_sorted(a: list[int], b: list[int]) -> float
Constraints: 0 <= len(a), len(b) <= 100_000; 1 <= len(a)+len(b); values fit 32-bit signed int.

Test cases:
1. a=[1,3], b=[2] -> 2.0
2. a=[1,2], b=[3,4] -> 2.5
3. a=[], b=[1] -> 1.0
4. a=[0,0], b=[0,0] -> 0.0
5. a=[-5,-3], b=[-4,-2] -> -3.5
"""
