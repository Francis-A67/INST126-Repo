`# Programming Component Exercise Module 3: Files

## Overview

In this assignment, you will practice reading from and writing to text files. File I/O is how your Python programs can persist and exchange data with the outside world — every time you save a file in an editor or load data from a CSV, you're using the same operations you'll practice here.

**Files in this folder:**
- `M3_Files_spec.md` - This file (instructions)
- `M3_Files_solution.py` - Your solution code (edit this file)
- `M3_Files_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)
- `myfile.txt`, `myfile2.txt`, `myfile3.txt` - Sample files for Q1
- `Subfile/`, `Subfile2/` - Subdirectories with files for Q2
- `listfile.txt`, `listfile2.txt`, `listfile3.txt` - Multi-line files for Q3
- `filtertest1.txt`, `filtertest2.txt` - Sample files for Q4

**How to complete this assignment:**
1. Read each problem below
2. Edit `M3_Files_solution.py` to fill in the stub functions
3. **Save** `M3_Files_solution.py`, then run `python M3_Files_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**IMPORTANT — Use relative paths!** For example, use `"myfile.txt"` (which refers to a file in the same folder as your script) or `"Subfile/subfile.txt"` (for a file in the `Subfile` subdirectory). **Don't** use absolute paths like `/Users/yourname/.../myfile.txt` — those only work on your machine, not on the TA's machine.

**About the "DO NOT MODIFY" lines at the top of the .py files:** You'll notice a couple of lines at the top of each `.py` file that say `DO NOT MODIFY`. These lines make sure Python can find the data files that live in this folder, regardless of how your IDE (VS Code, Thonny, etc.) runs the script. Just leave them alone — they won't affect your code.

**Common gotchas:**
- **Always close files after opening them.** The cleanest way is to use a `with open(...)` block — Python closes the file for you automatically when the block ends.
- **`read()` vs. `readlines()` vs. looping over the file.** Each one gives you a different result — read the hints in each problem carefully.
- **Don't rename files or functions.** The tests rely on the exact function names.

---

## Q1: Read the contents of a file

Fill in the function body of `read_text_file` that takes a filename and returns the entire contents of that file as a single string.

**Bonus (0.25 pts):** Use a `with open(...)` block so you don't have to explicitly close the file.

**Function to modify in `M3_Files_solution.py`:**
```python
def read_text_file(filename):
```

**Example test inputs and correct outputs:**
```python
read_text_file("myfile.txt")
# should return "In INST126, we learn problem formulation and Python."
```

See more test cases in `M3_Files_tests.py` under `test_read_text_file`.

---

## Q2: Read a file from a subdirectory

Fill in the function body of `read_subdirect` that takes a filename and a subdirectory name, and returns the contents of the file in that subdirectory as a string.

**Bonus (0.25 pts):** Use the `os` module (specifically `os.path.join`) to build the file path instead of concatenating strings.

**Function to modify in `M3_Files_solution.py`:**
```python
def read_subdirect(filename, subdir):
```

**Example test inputs and correct outputs:**
```python
read_subdirect("subfile.txt", "Subfile")
# should return "You accessed the subfile!"
```

*Hint: you may find f-strings helpful for building the path, e.g., `f"{subdir}/{filename}"`.*

See more test cases in `M3_Files_tests.py` under `test_read_subdirect`.

---

## Q3: Read a file into a list of lines

Fill in the function body of `file_to_list` that takes a filename and returns a list where each element is one line from the file.

Use Python's built-in file method that returns lines as a list. You should expect the `\n` (newline) character to appear at the end of every line *except* the last one.

**Function to modify in `M3_Files_solution.py`:**
```python
def file_to_list(filename):
```

**Example test inputs and correct outputs:**
```python
file_to_list("listfile.txt")
# should return ['a\n', 'b\n', 'c\n', 'd\n', 'e\n', 'f\n', 'g']
```

See more test cases in `M3_Files_tests.py` under `test_file_to_list`.

---

## Q4: Filter lines of a file by keyword

Fill in the function body of `filter_lines` that takes a filename and a keyword, and returns a list of only the lines from the file that contain the keyword.

You can assume the file contents are all lowercase, so you don't need to worry about case sensitivity. You can leave trailing newline characters (`\n`) on the lines if you want — the tests strip them before comparing.

**Bonus (0.25 pts):** Use Python's built-in `filter()` function (combined with a helper function or lambda) instead of a regular for loop with if-else.

**Function to modify in `M3_Files_solution.py`:**
```python
def filter_lines(filename, keyword):
```

**Example test inputs and correct outputs:**
```python
filter_lines("filtertest1.txt", "name")
# should return (after stripping whitespace):
# ['hello my name is sarah', 'what is your name?']
```

See more test cases in `M3_Files_tests.py` under `test_filter_lines`.

---

## Q5: Write contents to a new file

Fill in the function body of `create_new_file` that takes a filename and a content string, writes the content to a new file with that name, and then returns the contents of the file after reading it back.

**Function to modify in `M3_Files_solution.py`:**
```python
def create_new_file(filename, content):
```

**Example test inputs and correct outputs:**
```python
create_new_file("helloworld.txt", "Hello world")
# should create a file called "helloworld.txt" containing "Hello world"
# and return "Hello world"
```

See more test cases in `M3_Files_tests.py` under `test_create_new_file`.
