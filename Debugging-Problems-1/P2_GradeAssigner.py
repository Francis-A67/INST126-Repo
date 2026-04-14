"""
Debugging Practice: Problem 2 - Grade Letter Assigner
=====================================================
Intent: Assign a letter grade based on a numeric score.
90+ = A, 80-89 = B, 70-79 = C, 60-69 = D, below 60 = F
"""

score = 95
"""
Do not have python 3.10 but logic should be fine
match score:
    case x if x >= 90:
        print("Your grade is:", 'A')
    case x if x >= 80 and x <= 89:
        print("Your grade is:", 'B')
    case x if x >= 70 and x <= 79:
        print("Your grade is:", 'C')
    case x if x >= 60 and x <= 69:
        print("Your grade is:", 'D')
    case _:
        print("Your grade is:", 'F')
"""

if score >= 90:
    grade = "A"
elif score >= 80:
    grade = "B"
elif score >= 70:
    grade = "C"
elif score >= 60:
    grade = "D"
else:
    grade = "F"

print("Your grade is:", grade)

