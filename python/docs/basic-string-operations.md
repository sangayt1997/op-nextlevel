## Basic String Operations

**Definition:** A string is a sequence of characters. You can access characters
by index, extract part of a string with a slice, search for text, split text into
a list, or join pieces together. Strings are immutable: methods such as `strip()`
and `lower()` return new strings instead of changing the original. A slice
`[start:stop]` includes the start position and excludes the stop position.

**Real-World Example:** Tidying a handwritten contact list is similar to cleaning
text: remove extra spaces, standardize capitalization, and separate names.

**Code Snippet:**

```python
raw_name = "  Pema Dorji  "
name = raw_name.strip()        # Remove leading and trailing whitespace.
print(name.lower())           # pema dorji
print(name[0])                # P: the first character
print(name[:4])               # Pema: characters at indexes 0 through 3
print("Dorji" in name)        # True: substring search is case-sensitive.

parts = name.split()          # Split on whitespace: ['Pema', 'Dorji']
print("-".join(parts))        # Pema-Dorji
print(name.replace("Pema", "Sonam"))  # Sonam Dorji
```

**When to Use:**

- Clean user input before storing or comparing it.
- Search, extract, or replace parts of text.
- Break simple text into pieces or combine pieces into a single string.

### Text, indexes, and new strings

Python strings contain Unicode text, so they can represent many writing systems.
`len(text)` counts Unicode code points, which do not always correspond one-to-one
with visible characters, especially for emoji and combined accents. For ordinary
ASCII examples, each visible character occupies one position.

```python
word = "Python"
print(len(word))       # 6
print(word[-1])        # n
print(word[1:4])       # yth: indexes 1, 2, and 3.
print(word[::-1])      # nohtyP: step -1 reverses this simple text.
word = "J" + word[1:]  # Build a new string; word[0] = "J" would fail.
print(word)            # Jython
print("line one\nline two")  # Escape sequence for a newline.
```

An empty string has length zero; accessing its first character raises `IndexError`.
Slicing beyond an end is allowed. Reversing code points is not a universal way to
reverse human-language text with combined characters.

### Useful methods

| Method or expression | Purpose |
| --- | --- |
| `text.strip()` | Remove whitespace at both ends |
| `text.casefold()` | Prepare text for many caseless comparisons |
| `text.startswith("pre")` | Check a prefix |
| `text.endswith(".txt")` | Check a suffix |
| `text.removeprefix("pre")` | Remove one exact leading prefix if present |
| `text.removesuffix(".txt")` | Remove one exact trailing suffix if present |
| `text.find("x")` | First matching index, or `-1` when absent |
| `text.split(",")` | Split using a literal separator |
| `", ".join(parts)` | Combine strings with a separator |

```python
filename = "  notes.txt  ".strip()
print(filename.removesuffix(".txt"))  # notes
print("Straße".casefold() == "STRASSE".casefold())  # True
print("a,,b".split(","))  # ['a', '', 'b']: explicit separators retain empty parts.
print(" a  b ".split())  # ['a', 'b']: default split groups whitespace.
```

### Common mistakes

`strip(".txt")` removes any of those individual characters from both ends; it
does not remove an exact extension. Use `removesuffix()` for that purpose.
`find()` returns `-1` when missing; do not immediately use that result as an index
because `text[-1]` means the last character. Prefer `in` for a yes/no search.
`join()` requires string items. Assign the result of a string method when you
want to retain the changed text.

For real CSV files, use the standard `csv` module: simple splitting does not handle
quoted fields containing commas. Text (`str`) and encoded binary data (`bytes`)
are different types; use explicit encodings such as UTF-8 at file boundaries.
See [development essentials](development-essentials.md) for a file example.

### Practice

Turn `"  report.csv  "` into `"report"` using whitespace cleanup and exact suffix
removal. Confirm the original string remains unchanged unless you reassign its name.

### Reference

[String methods](https://docs.python.org/3.14/library/stdtypes.html#string-methods).

[Back to contents](README.md)
