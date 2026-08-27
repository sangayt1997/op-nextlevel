"""
Topic: Backtracking

Goal: Generate every permutation of a list of distinct integers by choosing an option, exploring,
and undoing the choice. Do not return duplicate permutations.

Suggested API: permutations(values: list[int]) -> list[list[int]]
Requirements: input values are distinct; the empty input has one permutation: the empty list.
Complexity target: O(n * n!) time; recursion depth O(n), excluding returned output.
Verification cases: [] -> [[]]; [1] -> [[1]]; [1,2] -> [[1,2],[2,1]];
[1,2,3] -> all six distinct permutations.
"""
