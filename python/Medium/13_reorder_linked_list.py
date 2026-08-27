"""
Problem: Reorder Linked List
Rearrange `L0 -> L1 -> ... -> Ln` in place to `L0 -> Ln -> L1 -> Ln-1 -> ...`. You may change
links but not node values, and must use O(1) auxiliary space.

Target API: reorder_list(head: ListNode | None) -> None
Constraints: 0 <= number of nodes <= 100_000.

Test cases (list notation after mutation):
1. [1,2,3,4] -> [1,4,2,3]
2. [1,2,3,4,5] -> [1,5,2,4,3]
3. [1] -> [1]
4. [] -> []
"""
