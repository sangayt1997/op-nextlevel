"""
Problem: Product Except Self
For each index, return the product of every array value except the one at that index. Do not
use division. Aim for O(n) time and O(1) extra space apart from the returned array.

Target API: product_except_self(nums: list[int]) -> list[int]
Constraints: 2 <= len(nums) <= 100_000; -30 <= nums[i] <= 30; every output fits 32-bit signed int.

Test cases:
1. [1, 2, 3, 4] -> [24, 12, 8, 6]
2. [-1, 1, 0, -3, 3] -> [0, 0, 9, 0, 0]
3. [0, 0, 5] -> [0, 0, 0]
4. [2, -3] -> [-3, 2]
"""
