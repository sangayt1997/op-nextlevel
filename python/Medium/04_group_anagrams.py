"""
Problem: Group Anagrams
Partition a list of lowercase words so words occur in the same group exactly when their letters
can be rearranged to match. Group order and word order within groups do not matter.

Target API: group_anagrams(words: list[str]) -> list[list[str]]
Constraints: 1 <= len(words) <= 10_000; 0 <= len(word) <= 100; words contain `a` through `z`.

Test cases (compare normalized groups):
1. ["eat","tea","tan","ate","nat","bat"] -> [["bat"],["nat","tan"],["ate","eat","tea"]]
2. [""] -> [[""]]
3. ["a"] -> [["a"]]
4. ["ab", "ba", "abc"] -> [["ab", "ba"], ["abc"]]
"""
