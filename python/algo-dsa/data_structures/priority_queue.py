"""
Topic: Priority Queue

Goal: Store `(priority, item)` entries so the item with smallest priority is removed first. Preserve
insertion order for equal priorities without comparing the items themselves.

Suggested API: class PriorityQueue with enqueue(item, priority), dequeue, peek, __len__
Requirements: build on your heap or implement heap mechanics directly; define underflow behavior.
Complexity targets: O(log n) enqueue/dequeue; O(1) peek.
Verification: mixed priorities; stable equal priorities; unorderable item objects; empty queue;
interleaved enqueue/dequeue.
"""
