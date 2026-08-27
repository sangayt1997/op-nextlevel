"""
Problem: Search a Rotated Array
An ascending array of distinct integers was rotated at an unknown pivot. Return the index of
`target`, or -1 if absent. Achieve O(log n) time.

Target API: search_rotated(nums: list[int], target: int) -> int
Constraints: 1 <= len(nums) <= 100_000; all values are distinct.

Test cases:
1. nums=[4,5,6,7,0,1,2], target=0 -> 4
2. nums=[4,5,6,7,0,1,2], target=3 -> -1
3. nums=[1], target=0 -> -1
4. nums=[3,1], target=1 -> 1
"""
