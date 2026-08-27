"""
Problem: Sliding Window Maximum
A window of width `k` moves one index at a time across `nums`. Return the maximum value in each
window, from left to right. Aim for O(n) time.

Target API: sliding_window_max(nums: list[int], k: int) -> list[int]
Constraints: 1 <= len(nums) <= 100_000; 1 <= k <= len(nums); -10^9 <= nums[i] <= 10^9.

Test cases:
1. nums=[1,3,-1,-3,5,3,6,7], k=3 -> [3,3,5,5,6,7]
2. nums=[1], k=1 -> [1]
3. nums=[9,8,7,6], k=2 -> [9,8,7]
4. nums=[1,1,1], k=3 -> [1]
"""
