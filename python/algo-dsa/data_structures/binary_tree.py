"""
Topic: Binary Tree

Goal: Define a binary-tree node and utilities for inserting values in level order, finding a value,
computing height, counting nodes, and producing preorder/inorder/postorder traversals.

Suggested API: class BinaryTree with insert_level_order, contains, height, size, and traversals
Invariants: each node has at most one left and one right child; size equals reachable node count.
Complexity targets: O(n) general search/traversal; O(h) recursive stack or O(w) BFS queue space.
Verification: empty tree; single node; balanced and skewed shapes; missing value; negative values.
"""
