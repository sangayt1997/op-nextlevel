"""
Problem: Linked List Cycle
Return whether a singly linked list contains a cycle. `pos` in the test notation is the
zero-based index to which the tail points, or -1 when the tail points to nothing. Do not mutate
the list and use O(1) auxiliary space.

Target API: has_cycle(head: ListNode | None) -> bool
Constraints: 0 <= number of nodes <= 100_000; -1 <= pos < number of nodes.

Test cases:
1. values=[3, 2, 0, -4], pos=1 -> True
2. values=[1, 2], pos=0 -> True
3. values=[1], pos=-1 -> False
4. values=[], pos=-1 -> False
"""
