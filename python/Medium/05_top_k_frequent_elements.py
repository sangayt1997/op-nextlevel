"""
Problem: Top K Frequent Elements
Return the `k` distinct values occurring most often in `nums`. The answer is guaranteed to be
unique, so no frequency tie crosses the selection boundary. Return values in any order.

Target API: top_k_frequent(nums: list[int], k: int) -> list[int]
Constraints: 1 <= len(nums) <= 100_000; 1 <= k <= number of distinct values.

Test cases (compare as sets):
1. nums=[1,1,1,2,2,3], k=2 -> {1,2}
2. nums=[1], k=1 -> {1}
3. nums=[4,4,-1,-1,-1,2], k=1 -> {-1}
4. nums=[3,3,3,2,2,1,1,1,1], k=2 -> {1,3}
"""
