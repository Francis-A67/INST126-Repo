"""
INST126 PCE Module 2: Iteration
================================
Fill in each function below. See M2_Iteration_spec.md for detailed instructions.
Run M2_Iteration_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Speed up a car until it is at least a minimum speed
def accelerate_to_target_speed(current_speed, min_speed):
    while current_speed < min_speed:
        current_speed += 1

    return current_speed


# Q2: Transform data in a list
def transform_numbers(nums, multiplier):
    transformed_nums = []

    for i in nums:
        transformed_nums.append(i * multiplier)
    
    return transformed_nums


# Q3: Filter a list for even numbers
def findEven(nums):
    evenNums = []

    for i in nums:
        if i % 2 == 0:
            evenNums.append(i)
    
    return evenNums


# Q4: Count odd numbers in a list
def countOdd(nums):
    num_odd = 0

    for i in nums:
        if i % 2 != 0:
            num_odd += 1
    
    return num_odd

# Q5: Combine two parallel lists into one
def combine_names_scores(names, scores):
    res = []

    for i in range(len(names)):
        res.append([names[i], scores[i]])
    
    return res
   
