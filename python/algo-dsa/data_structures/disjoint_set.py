"""
Topic: Disjoint Set Union (Union-Find)

Goal: Track a partition of elements into non-overlapping components. Implement path compression and
union by rank or size, and report whether two elements share a component.

Suggested API: class DisjointSet with find, union, connected, component_count
Invariants: each root represents one component; parent links form forests; component count decreases
only when union merges different roots.
Complexity target: O(alpha(n)) amortized find/union and O(n) storage.
Verification: initially separate elements; chained unions; redundant union; path compression;
invalid element handling; component count.
"""
