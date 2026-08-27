"""
Topic: Binary-Tree Breadth-First Search

Goal: Visit a binary tree level by level from left to right and return one value list per depth.
Use a queue rather than recursion.

Suggested API: level_order(root) -> list[list[int]]
Complexity target: O(n) time and O(w) auxiliary space, where w is maximum tree width.
Verification cases: [] -> []; [1] -> [[1]]; [3,9,20,None,None,15,7] ->
[[3],[9,20],[15,7]].
"""
