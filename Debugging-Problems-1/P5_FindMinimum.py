"""
Debugging Practice: Problem 5 - Find the Minimum
=================================================
Intent: Find the smallest number in a list (without using the min() function).
"""

numbers = [45, 12, 67, 23, 89, 34]

minimum = numbers[0]

for num in numbers:
    if num < minimum:
        minimum = num

print("The minimum value is:", minimum)
