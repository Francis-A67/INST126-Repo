"""
Scratchpad - Problem 2: Sensitive word redacter
=================================================
Use this file to experiment with your code before putting it in P2_solution.py.

HOW TO USE THIS FILE:
1. Write and test your code here first
2. Run this file to see the output: python P2_scratchpad.py
3. Once your code works, copy it into the function in P2_solution.py
4. Run the tests to verify: python P2_tests.py

This file is yours to experiment with - feel free to add, change, or delete anything here!
"""

# Try out different approaches here:

words = ['she', 'sells', 'sea-shells']
sensitive_words = ['she', 'sea-shells']

# Your experimental code:
# Think about: how do you check if a word is in the sensitive list?
# What do you add to the output list in each case?
redacted_words = []
output_msg = ""
count = 0

for word in words:
    if word in sensitive_words:
        redacted_words.append("REDACTED")
        count += 1
    else:
        redacted_words.append(word)

output_msg = f"Redacted {count} instances of sensitive words"

print(redacted_words, output_msg)

# Add more experiments below as needed...
