"""
Debugging Practice: Problem 4 - Sum Up Scores
==============================================
Intent: Calculate the total of all scores in a list.
"""

scores = ["10", "20", "30"]

total = 0
for score in scores:
    total = total + int(score)

print("Total score:", total)
