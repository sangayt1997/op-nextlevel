"""
Topic: Binary Min-Heap

Goal: Store a complete binary tree in an array while preserving the min-heap property. Implement
construction, insertion, minimum lookup, minimum removal, and arbitrary heap validation.

Suggested API: class MinHeap with heapify, push, peek, pop, __len__
Invariant: every parent value is <= each child value; array indices encode parent/child links.
Complexity targets: O(n) heapify; O(log n) push/pop; O(1) peek.
Verification: ascending/descending inputs; duplicates; repeated pop returns sorted order; underflow;
one-element heap.
"""
