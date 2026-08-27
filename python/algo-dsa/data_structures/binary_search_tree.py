"""
Topic: Binary Search Tree

Goal: Maintain the ordering invariant while inserting, searching, and deleting values. Deletion must
handle leaf, one-child, and two-child nodes. Choose and document a duplicate-value policy.

Suggested API: class BinarySearchTree with insert, contains, remove, min_value, inorder
Invariant: every left-subtree value is smaller and every right-subtree value is larger, subject to
your documented duplicate policy.
Complexity target: O(h) per update/search; O(log n) when balanced and O(n) when skewed.
Verification: delete root/leaf/one-child/two-child; sorted inorder output; empty tree; duplicates.
"""
