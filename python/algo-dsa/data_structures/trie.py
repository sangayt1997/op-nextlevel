"""
Topic: Trie (Prefix Tree)

Goal: Store lowercase words character by character. Support insertion, exact-word search, prefix
search, and deletion without removing nodes still required by another word.

Suggested API: class Trie with insert, contains, starts_with, remove
Invariants: word termination is distinct from path existence; shared prefixes remain valid.
Complexity target: O(L) time per operation, where L is the input word/prefix length.
Verification: "app" and "apple" share a prefix; exact vs prefix search; empty string policy;
delete one shared-prefix word; missing word deletion.
"""
