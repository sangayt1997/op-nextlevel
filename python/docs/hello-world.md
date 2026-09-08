## Hello, World!

**Definition:** A small first program that displays a message. Python's `print()`
function writes text or other values to the terminal so you can see program output.

**Real-World Example:** Like saying hello when you enter a room, this program
announces that it is running.

**Code Snippet:**

```python
# Quotation marks tell Python that this value is text.
print("Hello, World!")  # Displays: Hello, World!
```

**When to Use:**

- Check that Python is installed and your script runs.
- Display instructions or results to someone using a program.
- Inspect values while learning or debugging.

### Running your first file

Python is an interpreter: a program that executes Python code. A script is a text
file containing that code. An editor is where you write it; a terminal is where
you enter commands to run it.

1. Install a stable Python 3 release from [python.org](https://www.python.org/downloads/).
2. Save the example above as `hello.py` in a practice folder.
3. Open a terminal in that folder and run these commands on macOS or Linux:

```sh
python3 --version
python3 hello.py
```

On Windows, use `py --version` and `py hello.py`. Expected script output:

```text
Hello, World!
```

Running `python3` (or `py`) without a filename opens the interactive interpreter,
also called the REPL. Its `>>>` prompt means it is waiting for Python code.
Do not copy `>>>` into a script. Enter `exit()` to leave the interpreter.
Terminal commands such as `python3 hello.py` belong in the terminal, not inside
Python code. A script runs statements from top to bottom; save changes before
running it again.

### Understanding the syntax

In `print("Hello, World!")`, `print` names a built-in function, parentheses call
it, and the quoted text is the argument supplied to it. Single or double quotes
work; use a matching pair. A `#` starts a comment outside a string. Comments
explain intent and are not executed. Python is case-sensitive: `Print` and `print`
are different names. Semicolons are unnecessary for ordinary lines of Python.

```python
print("Learning", "Python")  # Separate arguments with commas; output uses spaces.
print("First line\nSecond line")  # \n inserts a newline within text.
```

### Common mistakes and debugging

- `SyntaxError`: Python cannot parse the code. Check quotes, parentheses, and colons.
- `NameError`: a name is not defined. Check spelling and capitalization.
- “Can't open file”: check the filename and the terminal's current folder.
- Code inside later `if`, `for`, and `def` blocks must be indented consistently.
  Use four spaces per level and configure your editor to insert spaces, not tabs.

An error report usually identifies a file and line. Read its final error message
first, then inspect the indicated line and the preceding line. Errors are feedback;
change one thing, save, and rerun.

### Practice

Print your name and a learning goal on separate lines. Expected result: two lines
of text, without quotation marks around the output.

### Reference

[Using the Python interpreter](https://docs.python.org/3.14/tutorial/interpreter.html).

[Back to contents](README.md)
