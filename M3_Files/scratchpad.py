"""
Scratchpad - M3 Files
=======================
Use this file to experiment with your code before putting it in M3_Files_solution.py.

HOW TO USE THIS FILE:
1. Write and test your code here first
2. Run this file to see the output: python scratchpad.py
3. Once your code works, copy it into the function in M3_Files_solution.py
4. Run the tests to verify: python M3_Files_tests.py

This file is yours to experiment with - feel free to add, change, or delete anything here!
"""

# ---- DO NOT MODIFY the lines below ----
# This ensures Python can find the data files in this folder,
# regardless of where your IDE runs the script from.
import os as _os
_os.chdir(_os.path.dirname(_os.path.abspath(__file__)))
# ---- DO NOT MODIFY the lines above ----

# Try out different approaches here:

# Example: reading a file with a `with` block (auto-closes the file)
with open("myfile.txt") as f:
    contents = f.read()
print(contents)

# Example: reading a file line by line
with open("listfile.txt") as f:
    lines = f.readlines()
print(lines)


# Add more experiments below as needed...
