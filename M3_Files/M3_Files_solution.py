"""
INST126 PCE Module 3: Files
=============================
Fill in each function below. See M3_Files_spec.md for detailed instructions.
Run M3_Files_tests.py to check your work.

IMPORTANT:
- Do not change the function names — the tests rely on these exact names.
- Use relative paths (e.g., "myfile.txt" or "Subfile/subfile.txt"), NOT absolute paths.
"""

# ---- DO NOT MODIFY the lines below ----
# This ensures Python can find the data files in this folder,
# regardless of where your IDE runs the script from.
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
# ---- DO NOT MODIFY the lines above ----

# Q1: Read the contents of a file
def read_text_file(filename):
    with open(filename) as f:
        return f.read()


# Q2: Read a file from a subdirectory
def read_subdirect(filename, subdir):
    path = os.path.join(subdir, filename)
    with open(path) as f:
        return f.read()


# Q3: Read a file into a list of lines
def file_to_list(filename):
    with open(filename) as f:
        return f.readlines()


# Q4: Filter lines of a file by keyword
def filter_lines(filename, keyword):
    with open(filename) as f:
        res = list(filter(lambda x: keyword in x, f.readlines()))
    return res


# Q5: Write contents to a new file
def create_new_file(filename, content):
    with open(filename, 'w') as f:
        f.write(content)
    return content
    