"""
Problem: Maximum Tree Depth
Return the number of nodes on the longest path from a binary tree's root to any leaf. An empty
tree has depth 0.

Target API: max_depth(root: TreeNode | None) -> int
Constraints: 0 <= number of nodes <= 100_000; -10^4 <= node.value <= 10^4.

Test cases (level-order notation):
1. [3, 9, 20, None, None, 15, 7] -> 3
2. [1, None, 2] -> 2
3. [] -> 0
4. [1] -> 1
"""
