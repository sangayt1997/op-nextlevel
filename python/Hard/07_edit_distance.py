"""
Problem: Edit Distance
Return the fewest single-character operations needed to transform `source` into `target`.
Allowed operations are insertion, deletion, and replacement; each costs one.

Target API: edit_distance(source: str, target: str) -> int
Constraints: 0 <= len(source), len(target) <= 1_000; strings contain lowercase English letters.

Test cases:
1. source="horse", target="ros" -> 3
2. source="intention", target="execution" -> 5
3. source="", target="abc" -> 3
4. source="abc", target="abc" -> 0
5. source="a", target="" -> 1
"""
