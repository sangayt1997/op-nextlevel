"""
Topic: Adjacency-List Graph

Goal: Represent a directed or undirected graph with a neighbor collection per vertex. Support vertex
and edge insertion/removal, neighbor lookup, membership, and traversal-friendly iteration.

Suggested API: class AdjacencyListGraph with add/remove_vertex, add/remove_edge, neighbors,
vertices, edges
Invariants: no dangling neighbor references; undirected edges appear symmetrically; document policies
for duplicate edges and self-loops.
Complexity targets: O(1) average vertex/edge insertion with hash-based neighbors; O(V+E) storage.
Verification: isolated vertices; directed vs undirected behavior; cycles; deletion cleanup; self-loop.
"""
