"""
Problem: Merge Two Sorted Lists
Merge two ascending singly linked lists by relinking their existing nodes. Return the head of
the ascending result. Either input may be empty.

Target API: merge_two_lists(head_a: ListNode | None, head_b: ListNode | None) -> ListNode | None
Constraints: each list has 0..50 nodes; -100 <= node.value <= 100; both inputs are sorted.

Test cases (list notation):
1. [1, 2, 4], [1, 3, 4] -> [1, 1, 2, 3, 4, 4]
2. [], [] -> []
3. [], [0] -> [0]
4. [-3, 2], [-2, 5] -> [-3, -2, 2, 5]
"""
