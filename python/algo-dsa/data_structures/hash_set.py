"""
Topic: Hash Set

Goal: Store unique hashable values with your own bucket storage. Support add, membership, removal,
size, and iteration while resolving collisions correctly.

Suggested API: class HashSet with add, remove, __contains__, __len__, __iter__
Invariants: adding an existing value does not change size; resizing preserves every value.
Complexity targets: O(1) average add/contains/remove and O(n) worst case.
Verification: duplicates; colliding custom values; growth; remove present/missing values; empty set.
"""
