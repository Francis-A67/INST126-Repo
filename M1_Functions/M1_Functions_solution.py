"""
INST126 PCE Module 1: Functions
===============================
Fill in each function below. See M1_Functions_spec.md for detailed instructions.
Run M1_Functions_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Convert code into a function (average)
def average(x, y):
    # Your code here
    result = (x + y) / 2  # TODO: replace with your solution
    return result


# Q2: Convert code into a function (string_concat)
def string_concat(s1, s2):
    # Your code here
    result = s1 + s2 # TODO: replace with your solution
    return result


# Q3: Fix a broken function (multiply)
# There is something wrong with this function. Fix it!
def multiply(x, y):
    result = x * y
    return result  


# Q4: Fix another broken function (compute_tip)
# There is something wrong with this function. Fix it!
def compute_tip(x, y):
    tip = x * y / 100 
    return tip


# Q5: Fix a function with missing return (square)
# There is something wrong with this function. Fix it!
def square(x):
    result = x * x
    return result


# Q6: Function chaining (double and quadruple)
# Write double(x) to return x * 2
def double(x):
    # Your code here
    result = x * 2  # TODO: replace with your solution
    return result


# Write quadruple(x) to return x * 4 BY CALLING double() TWICE
def quadruple(x):
    # Your code here - use double() twice!
    result = double(x) + double(x)  # TODO: replace with your solution
    return result
