"""
Problem: Two Sum
Given an integer array `nums` and integer `target`, return the two distinct indices whose
values add to `target`. Exactly one valid pair exists; do not reuse an element. Return the
indices in either order.

Target API: two_sum(nums: list[int], target: int) -> list[int]
Constraints: 2 <= len(nums) <= 10_000; -10^9 <= nums[i], target <= 10^9.

Test cases:
1. nums=[2, 7, 11, 15], target=9 -> [0, 1]
2. nums=[3, 2, 4], target=6 -> [1, 2]
3. nums=[3, 3], target=6 -> [0, 1]
4. nums=[-5, 8, 13, 2], target=7 -> [0, 2]
"""
