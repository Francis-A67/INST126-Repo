"""
INST126 PCE Module 2: Lists
=============================
Fill in each function below. See M2_Lists_spec.md for detailed instructions.
Run M2_Lists_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Create a list
def create_list(item_string, item_int, item_float, item_list):
    return [item_string, item_int, item_float, item_list]  # TODO: replace with your solution


# Q2: Check if list has at least N items
def min_list_len(input_list, min_length):
    # write your code here
    return len(input_list) >= min_length  # TODO: replace with your solution


# Q3: Get the first N items from a list
def get_first_n(items, n):
    return items[:n]  # TODO: replace with your solution


# Q4: Find the biggest number in a list
def find_biggest(nums):
    res = nums[0]

    for i in range(len(nums)):
        if nums[i] > res:
            res = nums[i]

    return res
   


# Q5: Compute the range of values in a list
def compute_range(numbers):
    # write your code here
    return max(numbers) - min(numbers)  # TODO: replace with your solution


# Q6: Retrieve the nth item from a list
def get_nth_item(items, psn):
    if psn < len(items):
        return items[psn]
    else:
        return "ERROR: list is not that long!"  # TODO: replace with your solution
