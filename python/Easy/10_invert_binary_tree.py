"""
Problem: Invert a Binary Tree
Mirror a binary tree by swapping the left and right child of every node. Return the root of the
modified tree.

Target API: invert_tree(root: TreeNode | None) -> TreeNode | None
Constraints: 0 <= number of nodes <= 100_000; -10^4 <= node.value <= 10^4.

Test cases (level-order notation):
1. [4, 2, 7, 1, 3, 6, 9] -> [4, 7, 2, 9, 6, 3, 1]
2. [2, 1, 3] -> [2, 3, 1]
3. [] -> []
4. [1] -> [1]
"""
