"""
INST126 PCE Module 1: Conditionals
==================================
Fill in each function below. See M1_Conditionals_spec.md for detailed instructions.
Run M1_Conditionals_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Test if a number is even
def is_even(num):
    result = (num % 2) == 0  # TODO: replace with your solution
    return result


# Q2: Speeding ticket algorithm
def speeding_ticket(speed, limit):
    # Your code here
    result = None

    if speed > (limit + 10):
        result = "ticket"
    elif speed > limit:
        result = "grace"
    else:
        result = "ok"
    return result


# Q3: A complex Boolean expression
def complex_boolean_numfilter(x):
    # Your code here
    result = (x % 2 != 0) and 3 < x < 73

    return result


# Q4: Check if a day is a weekend (uses 'or')
def is_weekend(day):
    # Your code here
    result = None 

    if day == "Saturday" or day == "Sunday":
        result = True
    else:
        result = False
    return result


# Q5: Check if you can register for a class (uses 'not')
def can_register(is_full, is_closed):
    # Your code here
    result = None

    if not is_full and not is_closed:
        result = True
    else:
        result = False

    return result


# Q6: Determine if someone can ride a rollercoaster (compound 'and'/'or')
def can_ride_rollercoaster(height, with_adult):
    # Your code here
    result = None 

    if height >= 48:
        result = True
    elif height >= 36 and with_adult:
        result = True
    else:
        result = False
    
    return result


# BONUS Q7: Check if a day is a workday (uses 'not' to negate)
def is_workday(day):
    # Your code here
    result = None  

    if day != "Saturday" and day != "Sunday":
        result = True
    else:
        result = False
    
    return result
