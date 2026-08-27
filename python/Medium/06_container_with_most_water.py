"""
Problem: Container With Most Water
Vertical lines stand at unit-spaced indices with heights `height[i]`. Choose two lines; the
shorter height times their index distance is the water held. Return the maximum possible area.

Target API: max_container_area(height: list[int]) -> int
Constraints: 2 <= len(height) <= 100_000; 0 <= height[i] <= 10_000.

Test cases:
1. [1,8,6,2,5,4,8,3,7] -> 49
2. [1,1] -> 1
3. [4,3,2,1,4] -> 16
4. [0,2] -> 0
"""
