"""
Topic: Dynamic Array

Goal: Build a resizable array backed by fixed-capacity storage. Grow capacity when full and support
indexed access, replacement, append, insertion, and removal while tracking logical size.

Suggested API: class DynamicArray with __len__, __getitem__, __setitem__, append, insert, pop
Invariants: 0 <= size <= capacity; elements occupy indices `0..size-1`; reject invalid indices.
Complexity targets: O(1) access; amortized O(1) append; O(n) insertion/removal.
Verification: append beyond initial capacity; insert at front/middle/end; pop to empty; invalid index;
stored order remains correct after multiple resizes.
"""
