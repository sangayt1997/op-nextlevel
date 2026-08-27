"""
Problem: Validate a Binary Search Tree
Return whether every node in a binary tree satisfies the strict BST invariant: all values in its
left subtree are smaller and all values in its right subtree are larger. Duplicate values fail.

Target API: is_valid_bst(root: TreeNode | None) -> bool
Constraints: 0 <= number of nodes <= 100_000; -2^31 <= node.value <= 2^31-1.

Test cases (level-order notation):
1. [2,1,3] -> True
2. [5,1,4,None,None,3,6] -> False
3. [2,2,3] -> False
4. [] -> True
"""
