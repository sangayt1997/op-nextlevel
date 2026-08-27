"""
Problem: Best Time to Trade Once
`prices[i]` is a stock price on day `i`. Choose one day to buy and a later day to sell.
Return the greatest possible profit, or 0 when no profitable trade exists.

Target API: max_profit(prices: list[int]) -> int
Constraints: 1 <= len(prices) <= 100_000; 0 <= prices[i] <= 10^6.

Test cases:
1. [7, 1, 5, 3, 6, 4] -> 5
2. [7, 6, 4, 3, 1] -> 0
3. [2, 4, 1] -> 2
4. [5] -> 0
"""
