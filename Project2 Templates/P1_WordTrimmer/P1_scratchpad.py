"""
Scratchpad - Problem 1: Word trimmer
======================================
Use this file to experiment with your code before putting it in P1_solution.py.

HOW TO USE THIS FILE:
1. Write and test your code here first
2. Run this file to see the output: python P1_scratchpad.py
3. Once your code works, copy it into the function in P1_solution.py
4. Run the tests to verify: python P1_tests.py

This file is yours to experiment with - feel free to add, change, or delete anything here!
"""

# Try out different approaches here:

words = ["apple", "banana", "elephant"]
M = 5

# Your experimental code:
# Think about: how do you check if a word is too long?
# How do you truncate a string to M characters?
# How do you add "..." to the end?

for word in words:
    if len(word) > M:
        print(f"'{word}' is too long! Truncated: '{word[:M]}...'")
    else:
        print(f"'{word}' is fine")

# Once this works, put the logic into a function in P1_solution.py


# Add more experiments below as needed...
