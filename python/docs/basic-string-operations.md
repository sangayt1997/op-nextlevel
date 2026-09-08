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

[Back to contents](README.md)
