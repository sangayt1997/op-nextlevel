"""
Topic: Graph Depth-First Search

Goal: Traverse every vertex reachable from a start vertex in an adjacency-list graph. Return the
visitation order. Visit neighbors in the order stored and never visit a vertex twice.

Suggested API: dfs(graph: dict[int, list[int]], start: int) -> list[int]
Requirements: support cycles, disconnected graphs, and a start vertex with no edges.
Complexity target: O(V + E) time and O(V) auxiliary space.
Verification cases: ({0:[1,2],1:[2],2:[0,3],3:[]}, 0) -> [0,1,2,3];
({5:[]}, 5) -> [5].
"""
