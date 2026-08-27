"""
Topic: Undirected Cycle Detection with Union-Find

Goal: Process undirected edges and return whether any edge joins vertices that are already in the
same connected component. Use a disjoint-set structure with path compression and union by rank/size.

Suggested API: has_undirected_cycle(num_vertices: int, edges: list[tuple[int, int]]) -> bool
Requirements: vertices are `0..num_vertices-1`; decide whether a self-loop counts as a cycle.
Complexity target: O((V + E) * alpha(V)) time and O(V) space.
Verification cases: (3, [(0,1),(1,2)]) -> False; (3, [(0,1),(1,2),(2,0)]) -> True;
(4, []) -> False.
"""
