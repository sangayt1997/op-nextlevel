"""
Problem: Subarray Sum Equals K
Count the non-empty contiguous subarrays whose values sum exactly to `k`. Values may be negative.

Target API: count_subarrays_with_sum(nums: list[int], k: int) -> int
Constraints: 1 <= len(nums) <= 100_000; -10^4 <= nums[i], k <= 10^4.

Test cases:
1. nums=[1,1,1], k=2 -> 2
2. nums=[1,2,3], k=3 -> 2
3. nums=[1,-1,0], k=0 -> 3
4. nums=[-1,-1,1], k=0 -> 1
"""
