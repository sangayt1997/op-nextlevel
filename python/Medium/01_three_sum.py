"""
Problem: Three Sum
Return every unique value triplet `[a, b, c]` from `nums` such that `a + b + c == 0`.
Indices in a triplet must be distinct. The result must not contain duplicate triplets; ordering
of triplets and values within them does not matter.

Target API: three_sum(nums: list[int]) -> list[list[int]]
Constraints: 3 <= len(nums) <= 3_000; -10^5 <= nums[i] <= 10^5.

Test cases (compare as sets of sorted tuples):
1. [-1, 0, 1, 2, -1, -4] -> {(-1,-1,2), (-1,0,1)}
2. [0, 1, 1] -> {}
3. [0, 0, 0] -> {(0,0,0)}
4. [-2, 0, 1, 1, 2] -> {(-2,0,2), (-2,1,1)}
"""
