"""
INST126 PCE Module 3: Dictionaries
====================================
Fill in each function below. See M3_Dictionaries_spec.md for detailed instructions.
Run M3_Dictionaries_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Create a dictionary from a key and value
from locale import format_string


def create_dictionary(k, v):
    hash_map = {k : v}

    return hash_map  # TODO: replace with your solution


# Q2: Check if a key is in a dictionary
def find_key(d, key):
    res = False

    if key in d:
        res = True

    return res  # TODO: replace with your solution


# Q3: Look up a value by its key (with graceful handling of missing keys)
def find_key_and_value(d, key):
    res = ""

    if key in d:
        res = f"The value {d[key]} corresponds to the key {key}"
    else:
        res = f"Key {key} not found in dictionary"
    return res  # TODO: replace with your solution


# Q4: Add a new key-value pair to a dictionary
def add_to_dict(d, key, value):
    d[key] = value
    return d  # TODO: replace with your solution


# Q5: Create a nested dictionary
def create_nested_dictionary(id, k1, v1, k2, v2):
    hash_map = {id : {k1 : v1, k2 : v2}}
    return hash_map  # TODO: replace with your solution


# Q6: Look up a value in a nested dictionary (with graceful handling of missing keys)
def find_nested_value(d, option, inner_key):
    if option in d and inner_key in d[option]:
        return d[option][inner_key]
    elif option not in d:
        return f"Key {option} not found in dictionary"
    else:
        return f"Key {inner_key} not found in {option}" 

# Q7: Update a value in a nested dictionary (with graceful handling of missing keys)
def update_nested_value(d, option, inner_key, value):
    if option in d:
        d[option][inner_key] = value
        return d
    else:
        return f"Key {option} not found in dictionary"


# Q8: Update a counter dictionary (use .get() with default for full credit)
def update_dict_count(d, key):
    d[key] = d.get(key, 0) + 1   
    return d  # TODO: replace with your solution


# BONUS Q9: Update a dictionary of lists (use .get() with default for full credit)
def update_dict_list(d, key, value):
    d[key] = d.get(key, []) + [value]
    return d  # TODO: replace with your solution


# BONUS Q10: Build a dictionary from two parallel lists
def dict_from_lists(keys_list, values_list):
    # write your code here
    return None  # TODO: replace with your solution


# BONUS Q11: Parse a list of strings into a dictionary
def list_to_dict(input_list, separator):
    # write your code here
    return None  # TODO: replace with your solution
