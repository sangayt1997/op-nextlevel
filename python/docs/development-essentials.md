## Development Essentials

**Definition:** Python development combines language syntax with a repeatable way
to run, organize, validate, and maintain programs. Read this guide after the ten
core lessons; the environment setup is useful from your first project.

**Real-World Example:** Knowing how to cook individual dishes is like knowing
Python syntax. Organizing ingredients, keeping recipes, and checking the finished
meal is like maintaining a working Python project.

**When to Use:**

- Start a project with its own dependencies.
- Turn experiments into reusable modules.
- Handle input and files without hiding errors.
- Check that code behaves correctly as it changes.

### 1. Use a project environment

A virtual environment gives a project its own installed packages, reducing
conflicts with other projects. It does not isolate the program's filesystem or
make untrusted code safe. The examples in these docs need only the standard
library: modules shipped with Python, with no third-party installation required.

From your own practice project folder, on macOS/Linux:

```sh
python3 -m venv .venv
source .venv/bin/activate
python --version
python -m pip --version
```

On Windows PowerShell:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python --version
python -m pip --version
```

If your Windows policy prevents activation, you can run
`.\.venv\Scripts\python.exe` directly instead of `python`. Activation changes which
interpreter your shell finds; your editor must also select the `.venv` interpreter.
`python -m pip` runs pip with that Python, avoiding mismatched installations.
Use `deactivate` to leave an activated environment. Do not commit `.venv/` or
`__pycache__/` to Git; place those patterns in your project's `.gitignore`.

When dependencies become necessary, document them using the project's existing
conventions. Learn `pyproject.toml` and the chosen dependency manager before
publishing a package; you do not need packaging machinery for a first script.

### 2. Validate input and handle specific errors

**Code Snippet:**

```python
def parse_age(text: str) -> int:
    """Convert a whole-number age and reject negative values."""
    age = int(text)  # Invalid numeric text raises ValueError.
    if age < 0:
        raise ValueError("Age must be zero or greater")
    return age


for text in ["20", "hello", "-1"]:
    try:
        age = parse_age(text)  # Only attempt the operation that may fail here.
    except ValueError as error:
        print(f"Invalid age: {error}")  # Explain the problem to the caller/user.
    else:
        print(f"Recorded age: {age}")   # Runs only if the try block succeeds.
```

`try` attempts work; `except` handles a specified exception; `raise` signals a
problem. Unhandled exceptions stop ordinary script execution and display a
traceback. Catch errors where you can provide useful recovery or context. Avoid
bare `except:` and silently ignoring failures.

For an interactive version, replace the sample text with `input("Age: ")`.
That call waits for keyboard input and returns a string. Keep input/output
separate from `parse_age()` so you can test its behavior without typing answers.
Type hints do not replace these runtime checks.

### 3. Organize code into modules

A module is a Python file you can import. Create these two files together in a
practice folder. These two blocks are a paired example, not standalone snippets.

Save as `pricing.py`:

```python
def total_cost(unit_price: int, quantity: int) -> int:
    """Return total cost in integer minor units, such as cents."""
    if unit_price < 0 or quantity < 0:
        raise ValueError("Price and quantity must be nonnegative")
    return unit_price * quantity
```

Save as `app.py` in the same folder:

```python
from pricing import total_cost  # Import a function from the neighboring module.


def main() -> None:
    print(total_cost(250, 3))  # 750 minor units.


if __name__ == "__main__":
    main()  # Run when executed as a script, not when imported as a module.
```

Run `python app.py` from that folder with your virtual environment active. Python
sets `__name__` to `"__main__"` for the entry script. Imports execute a module's
top-level statements the first time it is loaded in a process; the guard prevents
your application's main action from running just because another file imports it.

Avoid naming your files `random.py`, `json.py`, or after another module you intend
to import: your local file may hide the intended module. Avoid `from module import *`
because it obscures where names come from.

### 4. Read and write text deliberately

`pathlib.Path` represents filesystem paths. `with` manages a resource so the file
is closed even if the block raises an exception. This example uses a temporary
folder that is automatically cleaned up, so it does not overwrite your own files.

```python
from pathlib import Path
from tempfile import TemporaryDirectory

with TemporaryDirectory() as folder:
    path = Path(folder) / "notes.txt"  # Join a directory and filename.
    with path.open("w", encoding="utf-8") as file:
        file.write("Practice Python daily.\n")
    with path.open("r", encoding="utf-8") as file:
        text = file.read()
    print(text.strip())  # Practice Python daily.
```

For real files, `"r"` reads, `"w"` creates or **overwrites**, `"a"` appends, and
`"x"` creates a file only if it does not already exist. Check the path and mode
before writing. Relative paths are resolved from the process's working directory,
which may differ from the script's folder. Specify UTF-8 explicitly for portable
text files. Use `json` for JSON and `csv` for CSV rather than inventing a parser.

### 5. Test behavior

A test supplies an input and checks the expected outcome. Check ordinary cases,
boundaries such as zero, and invalid inputs. Save the following as `test_pricing.py`
beside the previous two files; it requires the `pricing.py` module above.

```python
import unittest

from pricing import total_cost


class TotalCostTests(unittest.TestCase):
    def test_three_items(self):
        self.assertEqual(total_cost(250, 3), 750)

    def test_zero_quantity(self):
        self.assertEqual(total_cost(250, 0), 0)

    def test_negative_quantity(self):
        with self.assertRaises(ValueError):
            total_cost(250, -1)


if __name__ == "__main__":
    unittest.main()
```

Run `python -m unittest -v` from the folder containing these files. You should see
three passing tests. `unittest` is included with Python; `assertEqual` compares an
actual result with an expected one, and `assertRaises` checks a failure case.
Do not use a plain `assert` statement to validate user input in application code:
Python can disable assertions with optimization flags. Use explicit checks and
exceptions there.

### 6. Maintain readable code

Use four-space indentation, descriptive names, small functions, and comments that
explain decisions. Read [PEP 8](https://peps.python.org/pep-0008/) as a style
reference, then follow the project's conventions. Formatters standardize layout,
linters flag suspicious code, type checkers analyze hints, and tests check actual
behavior; these tools solve different problems.

Keep passwords, tokens, and personal data out of source control and diagnostic
output. Use Git to make small, reviewable changes. Read error messages before
changing code, and make a minimal example when a bug is confusing.

### Practice

Create the three pricing files in a practice folder. Run the application and tests.
Add a test showing a negative unit price raises `ValueError`; you should now have
four passing tests. Then add an interactive input layer that catches invalid
integer input without changing `total_cost()`.

### What to learn next

Learn dictionaries, tuples, and sets in more depth, then exceptions, modules and
packages, file formats, comprehensions, and automated testing. Build a small command
line task tracker to connect these concepts. Generators, decorators, inheritance,
asynchronous programming, and frameworks can wait until a project needs them.

### References

- [Virtual environments](https://docs.python.org/3.14/tutorial/venv.html)
- [Errors and exceptions](https://docs.python.org/3.14/tutorial/errors.html)
- [Modules](https://docs.python.org/3.14/tutorial/modules.html)
- [File input/output](https://docs.python.org/3.14/tutorial/inputoutput.html#reading-and-writing-files)
- [Unit testing](https://docs.python.org/3.14/library/unittest.html)

[Back to contents](README.md)
