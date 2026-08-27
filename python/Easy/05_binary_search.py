"""
Problem: Binary Search
Given an ascending array of distinct integers and a target, return the target's index. Return
-1 when it is absent. Aim for logarithmic time.

Target API: binary_search(nums: list[int], target: int) -> int
Constraints: 0 <= len(nums) <= 100_000; -10^9 <= nums[i], target <= 10^9.

Test cases:
1. nums=[-1, 0, 3, 5, 9, 12], target=9 -> 4
2. nums=[-1, 0, 3, 5, 9, 12], target=2 -> -1
3. nums=[5], target=5 -> 0
4. nums=[], target=7 -> -1
"""
