"""
Topic: Adjacency-Matrix Graph

Goal: Represent a fixed-size directed or undirected graph with a V-by-V matrix. Support adding,
removing, and querying edges plus retrieving a vertex's neighbors.

Suggested API: class AdjacencyMatrixGraph with add_edge, remove_edge, has_edge, neighbors
Requirements: validate vertex indices; represent optional weights clearly; mirror undirected edges.
Complexity targets: O(1) edge updates/queries; O(V) neighbor lookup; O(V^2) storage.
Verification: zero-edge graph; directed and undirected modes; weighted edge; removal; invalid vertex.
"""
