"""
Problem: Add Two Numbers
Two non-empty linked lists encode non-negative integers in reverse digit order, one digit per
node. Add them and return the sum in the same representation. Inputs have no leading zero except
for the number zero itself.

Target API: add_two_numbers(a: ListNode, b: ListNode) -> ListNode
Constraints: each list has 1..100 nodes; 0 <= node.value <= 9.

Test cases (list notation):
1. [2,4,3], [5,6,4] -> [7,0,8]
2. [0], [0] -> [0]
3. [9,9,9,9,9,9,9], [9,9,9,9] -> [8,9,9,9,0,0,0,1]
4. [5], [5] -> [0,1]
"""
