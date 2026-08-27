"""
Topic: Topological Sort

Goal: Order all vertices of a directed acyclic graph so every edge `u -> v` places `u` before
`v`. Return an empty list when a directed cycle makes such an order impossible.

Suggested API: topological_sort(num_vertices: int, edges: list[tuple[int, int]]) -> list[int]
Requirements: vertices are `0..num_vertices-1`; include isolated vertices; choose Kahn's algorithm
or DFS and document the choice.
Complexity target: O(V + E) time and O(V + E) space.
Verification cases: (4, [(0,1),(0,2),(1,3),(2,3)]) -> any valid order;
(2, [(0,1),(1,0)]) -> []; (3, []) -> any permutation of [0,1,2].
"""
