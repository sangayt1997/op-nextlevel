"""
Problem: Flood Fill
Starting at `(start_row, start_col)`, recolor that cell and all 4-directionally connected cells
having its original color. Return the resulting image.

Target API: flood_fill(image: list[list[int]], start_row: int, start_col: int, color: int) -> list[list[int]]
Constraints: 1 <= rows, columns <= 50; 0 <= image[r][c], color <= 255; start is in bounds.

Test cases:
1. [[1,1,1],[1,1,0],[1,0,1]], start=(1,1), color=2 -> [[2,2,2],[2,2,0],[2,0,1]]
2. [[0,0,0],[0,0,0]], start=(0,0), color=0 -> [[0,0,0],[0,0,0]]
3. [[1]], start=(0,0), color=3 -> [[3]]
"""
