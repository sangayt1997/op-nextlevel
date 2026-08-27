"""
Topic: Binary-Tree Depth-First Search

Goal: Implement preorder, inorder, and postorder traversal for a binary tree. Return values in
visitation order and handle an empty root.

Suggested APIs: preorder(root) -> list[int]; inorder(root) -> list[int];
postorder(root) -> list[int]
Complexity target: O(n) time and O(h) traversal stack space, where h is tree height.
Verification tree: [1,2,3,4,5] level order. Preorder -> [1,2,4,5,3];
inorder -> [4,2,5,1,3]; postorder -> [4,5,2,3,1]; empty tree -> [].
"""
