"""
Topic: Hash Map

Goal: Map hashable keys to values using your own bucket storage and collision strategy. Support
replacement, lookup, membership, deletion, resizing, and iteration over entries.

Suggested API: class HashMap with put, get, remove, __contains__, __len__, items
Invariants: keys are unique; collisions preserve every entry; resizing does not lose mappings.
Complexity targets: O(1) average put/get/remove and O(n) worst case.
Verification: colliding custom keys; replace existing value; resize; remove missing key; `None` value;
all entries remain accessible after growth.
"""
