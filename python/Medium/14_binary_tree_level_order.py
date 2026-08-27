"""
Problem: Binary Tree Level Order
Return a binary tree's values level by level from left to right, with one list per depth.

Target API: level_order(root: TreeNode | None) -> list[list[int]]
Constraints: 0 <= number of nodes <= 100_000; -10^4 <= node.value <= 10^4.

Test cases (input is level-order notation):
1. [3,9,20,None,None,15,7] -> [[3],[9,20],[15,7]]
2. [1] -> [[1]]
3. [] -> []
4. [1,2,3,4,None,None,5] -> [[1],[2,3],[4,5]]
"""
