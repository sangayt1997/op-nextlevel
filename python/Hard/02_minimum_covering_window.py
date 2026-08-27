"""
Problem: Minimum Covering Window
Return the shortest substring of `source` containing every character from `target`, including
duplicate multiplicities. Return an empty string when impossible. The answer is guaranteed unique.

Target API: minimum_window(source: str, target: str) -> str
Constraints: 1 <= len(source), len(target) <= 100_000; both contain ASCII characters.

Test cases:
1. source="ADOBECODEBANC", target="ABC" -> "BANC"
2. source="a", target="a" -> "a"
3. source="a", target="aa" -> ""
4. source="aa", target="aa" -> "aa"
5. source="cabefgecdaecf", target="cae" -> "aec"
"""
