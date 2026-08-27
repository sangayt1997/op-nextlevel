"""
Problem: Valid Brackets
Given a string containing only (), [], and {}, return whether every opening bracket is closed
by the same type in the correct nesting order.

Target API: is_valid_brackets(text: str) -> bool
Constraints: 0 <= len(text) <= 100_000; every character is one of `()[]{}`.

Test cases:
1. "()[]{}" -> True
2. "([{}])" -> True
3. "(]" -> False
4. "([)]" -> False
5. "" -> True
"""
