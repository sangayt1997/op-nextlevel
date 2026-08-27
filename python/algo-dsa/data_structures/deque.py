"""
Topic: Double-Ended Queue

Goal: Store elements so insertion, removal, and inspection are efficient at both the front and rear.
Use a circular buffer or doubly linked nodes rather than list front-shifting.

Suggested API: class Deque with append_left, append_right, pop_left, pop_right, peek_left,
peek_right, is_empty, __len__
Invariants: logical order remains correct across wraparound or link changes.
Complexity target: O(1) amortized time for all end operations.
Verification: operations on both ends; one-element transitions; wraparound/resizing; underflow.
"""
