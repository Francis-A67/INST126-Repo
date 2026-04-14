"""
Debugging Practice: Problem 3 - Count Matches
==============================================
Intent: Count how many times a target score appears in a list of scores.
"""

scores = ["90", "100", "85", "100", "70", "100"]
target = "100"

count = 0
for score in scores:
    if score == target:
        count = count + 1

print("Number of scores matching 100:", count)
