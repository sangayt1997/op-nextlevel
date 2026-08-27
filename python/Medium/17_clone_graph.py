"""
Problem: Clone a Graph
Given a node in a connected undirected graph, return a deep copy. Each node has a unique integer
label and a list of neighbor references. Return `None` for an empty graph.

Target API: clone_graph(node: GraphNode | None) -> GraphNode | None
Constraints: 0 <= number of nodes <= 100; no duplicate edges or self-loops.

Test cases (adjacency-list notation, row i describes node i+1):
1. [[2,4],[1,3],[2,4],[1,3]] -> equivalent deep copy with no shared nodes
2. [[]] -> one cloned node with no neighbors
3. [] -> None
4. [[2],[1]] -> two cloned nodes joined by one undirected edge
"""
