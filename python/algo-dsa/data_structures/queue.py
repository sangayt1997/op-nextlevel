"""
Topic: Queue

Goal: Implement first-in, first-out storage without shifting all elements on each removal.

Suggested API: class Queue with enqueue, dequeue, peek, is_empty, __len__
Requirements: choose and document the exception raised by dequeue/peek on an empty queue.
Complexity target: O(1) time for every operation and O(n) stored space.
Verification: enqueue 1,2,3 then dequeue -> 1,2,3; peek preserves the front; interleave operations;
transition to/from empty; handle underflow.
"""
