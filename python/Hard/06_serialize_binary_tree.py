"""
Problem: Serialize and Deserialize a Binary Tree
Design a `Codec` that converts any binary tree to a string and reconstructs an equivalent tree.
The format is your choice, but it must preserve structure and signed values, and round trips must
be deterministic: `deserialize(serialize(tree))` is structurally equal to `tree`.

Target API: class Codec with serialize(root) -> str and deserialize(data) -> TreeNode | None
Constraints: 0 <= number of nodes <= 100_000; -10^9 <= node.value <= 10^9.

Test cases (trees shown in level-order notation):
1. [1,2,3,None,None,4,5] -> round trip equals [1,2,3,None,None,4,5]
2. [] -> round trip equals []
3. [1] -> round trip equals [1]
4. [-1,0,2,None,3] -> round trip equals [-1,0,2,None,3]
5. Serializing the same tree twice -> identical strings
"""
