"""
Problem: House Robber
Each array value is money in a house. Adjacent houses cannot both be selected. Return the maximum
sum obtainable from any valid selection; selecting no house is allowed.

Target API: max_non_adjacent_sum(values: list[int]) -> int
Constraints: 0 <= len(values) <= 100_000; 0 <= values[i] <= 10^5.

Test cases:
1. [1,2,3,1] -> 4
2. [2,7,9,3,1] -> 12
3. [] -> 0
4. [5] -> 5
5. [0,0,0] -> 0
"""
