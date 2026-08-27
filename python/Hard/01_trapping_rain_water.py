"""
Problem: Trapping Rain Water
Non-negative bar heights have unit width. After rain, water can remain above a bar up to the
shorter of the tallest barriers on its left and right. Return the total trapped volume.

Target API: trapped_water(height: list[int]) -> int
Constraints: 1 <= len(height) <= 100_000; 0 <= height[i] <= 10^5.

Test cases:
1. [0,1,0,2,1,0,1,3,2,1,2,1] -> 6
2. [4,2,0,3,2,5] -> 9
3. [1,2,3,4] -> 0
4. [3,0,3] -> 3
5. [0] -> 0
"""
