"""
Problem: Number of Islands
In a rectangular grid of "1" (land) and "0" (water), count connected land components. Cells
connect only vertically and horizontally. The grid may be modified.

Target API: count_islands(grid: list[list[str]]) -> int
Constraints: 1 <= rows, columns <= 300; each cell is "0" or "1".

Test cases:
1. [["1","1","1"],["0","1","0"],["1","0","1"]] -> 3
2. [["1","1"],["1","1"]] -> 1
3. [["0","0"],["0","0"]] -> 0
4. [["1"]] -> 1
"""
