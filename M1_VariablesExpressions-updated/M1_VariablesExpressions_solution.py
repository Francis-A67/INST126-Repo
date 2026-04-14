"""
INST126 PCE Module 1: Variables and Expressions
================================================
Fill in each function below. See M1_VariablesExpressions_spec.md for detailed instructions.
Run M1_VariablesExpressions_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Add two numbers
def addition_function(x, y):
    # write the expression on the next line
    result = x + y  # TODO: replace None with your solution
    return result


# Q2: Increase the length of a string by one character
def extend_string(s):
    # write the expression on the next line
    result = s + "a" # TODO: replace None with your solution
    return result


# Q3: Decrease a number by a variable amount
def decrement_number(input_num, amount):
    # write the expression on the next line
    result = input_num - amount  # TODO: replace None with your solution
    return result


# Q4: Add two numbers that are represented as strings
def string_math(x, y):
    # write the expression on the next line
    result =  int(x) + int(y) # TODO: replace None with your solution
    return result


# Q5: Check if a number is even
def is_even(n):
    # write the expression on the next line
    result = (n % 2) == 0  # TODO: replace None with your solution
    return result


# Q6: Compute total cost with tax
def compute_total_cost(price, quantity, tax_rate):
    # write the expression on the next line
    result = (quantity * price) + (quantity * price * tax_rate)   # TODO: replace None with your solution
    return result


# Q7: Check if a score is a passing grade
def is_passing_grade(score):
    # write the expression on the next line
    result = score >= 60  # TODO: replace None with your solution
    return result
