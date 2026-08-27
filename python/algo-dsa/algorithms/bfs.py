"""
Topic: Graph Breadth-First Search

Goal: Traverse reachable vertices layer by layer using a queue. Also return each vertex's shortest
unweighted distance from the start. Visit neighbors in their stored order.

Suggested API: bfs_distances(graph: dict[int, list[int]], start: int) -> dict[int, int]
Requirements: support cycles and omit unreachable vertices from the result.
Complexity target: O(V + E) time and O(V) auxiliary space.
Verification cases: graph={0:[1,2],1:[3],2:[3],3:[]}, start=0 -> {0:0,1:1,2:1,3:2};
graph={0:[],1:[]}, start=0 -> {0:0}.
"""
