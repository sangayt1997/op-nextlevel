"""
Problem: Merge K Sorted Lists
Merge `k` ascending singly linked lists into one ascending list and return its head. Reuse input
nodes when possible. The list collection and individual lists may be empty.

Target API: merge_k_lists(lists: list[ListNode | None]) -> ListNode | None
Constraints: 0 <= k <= 10_000; total nodes <= 100_000; -10^4 <= node.value <= 10^4.

Test cases (list notation):
1. [[1,4,5],[1,3,4],[2,6]] -> [1,1,2,3,4,4,5,6]
2. [] -> []
3. [[]] -> []
4. [[],[-2,5],[0,3]] -> [-2,0,3,5]
"""
