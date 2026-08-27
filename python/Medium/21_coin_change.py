"""
Problem: Coin Change
Given distinct positive coin denominations and an amount, return the fewest coins needed to total
the amount. Each denomination may be used without limit. Return -1 when the amount is impossible.

Target API: min_coins(coins: list[int], amount: int) -> int
Constraints: 1 <= len(coins) <= 50; 1 <= coins[i] <= 10^4; 0 <= amount <= 10^4.

Test cases:
1. coins=[1,2,5], amount=11 -> 3
2. coins=[2], amount=3 -> -1
3. coins=[1], amount=0 -> 0
4. coins=[2,5,10,1], amount=27 -> 4
"""
