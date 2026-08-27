"""
Problem: Combination Sum
Given distinct positive candidates and a positive target, return every unique combination whose
sum is the target. A candidate may be chosen any number of times. Combination order is irrelevant.

Target API: combination_sum(candidates: list[int], target: int) -> list[list[int]]
Constraints: 1 <= len(candidates) <= 30; 1 <= candidates[i], target <= 500; under 150 answers.

Test cases (compare normalized combinations):
1. candidates=[2,3,6,7], target=7 -> [[2,2,3],[7]]
2. candidates=[2,3,5], target=8 -> [[2,2,2,2],[2,3,3],[3,5]]
3. candidates=[2], target=1 -> []
4. candidates=[1], target=2 -> [[1,1]]
"""
