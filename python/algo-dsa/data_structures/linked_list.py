"""
Topic: Singly Linked List

Goal: Implement nodes connected by `next` references and a list that tracks its head, tail, and
size. Support insertion and removal at both ends plus search by value.

Suggested API: class SinglyLinkedList with append, prepend, find, remove, __len__, __iter__
Invariants: an empty list has head=tail=None; a non-empty tail has next=None; size is exact.
Complexity targets: O(1) prepend/append; O(n) search and removal by value.
Verification: empty operations; one-node transitions; remove head/tail/middle; duplicates; iteration.
"""
