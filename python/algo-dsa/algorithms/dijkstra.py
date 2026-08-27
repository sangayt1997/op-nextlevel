"""
Topic: Dijkstra's Shortest-Path Algorithm

Goal: Find minimum distances from a source to all reachable vertices in a weighted directed graph.
Use a min-priority queue and ignore stale queue entries.

Suggested API: dijkstra(graph: dict[int, list[tuple[int, float]]], source: int) -> dict[int, float]
Precondition: all edge weights are non-negative. Omit unreachable vertices from the result.
Complexity target: O((V + E) log V) time and O(V + E) space with adjacency lists.
Verification cases: {0:[(1,4),(2,1)],1:[(3,1)],2:[(1,2),(3,5)],3:[]} from 0 ->
{0:0,1:3,2:1,3:4}; a single isolated source -> {source:0}.
"""
