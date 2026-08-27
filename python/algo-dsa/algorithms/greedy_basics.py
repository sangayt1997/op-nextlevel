"""
Topic: Greedy Fundamentals

Goal: Given coin denominations where a greedy choice is explicitly permitted, repeatedly choose
the largest coin not exceeding the remaining amount and return the selected coins.

Suggested API: greedy_change(coins: list[int], amount: int) -> list[int]
Preconditions: coins are distinct positive integers in descending order; amount is non-negative.
This exercise demonstrates greedy choices, not optimal change for arbitrary denominations.
Complexity target: O(amount / min(coins)) output-sensitive time and O(1) extra space.
Verification cases: ([25,10,5,1], 41) -> [25,10,5,1]; ([10,5,1], 0) -> [].
"""
