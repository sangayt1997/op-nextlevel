"""
Problem: Daily Temperatures
For each daily temperature, return how many days must pass before a strictly warmer day. Use 0
when no later warmer day exists.

Target API: days_until_warmer(temperatures: list[int]) -> list[int]
Constraints: 1 <= len(temperatures) <= 100_000; -100 <= temperatures[i] <= 150.

Test cases:
1. [73,74,75,71,69,72,76,73] -> [1,1,4,2,1,1,0,0]
2. [30,40,50,60] -> [1,1,1,0]
3. [30,60,90] -> [1,1,0]
4. [70,70] -> [0,0]
"""
