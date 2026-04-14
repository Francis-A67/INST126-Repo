"""
INST126 PCE Module 2: Strings
===============================
Fill in each function below. See M2_Strings_spec.md for detailed instructions.
Run M2_Strings_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Q1: Grab a character at a given position in a string
def index_string(s, psn):
    if psn >= len(s):
        return "ERROR: string is not that long!"
    return s[psn]

# Q2: Get the last N characters of a string
def get_last_n_chars(s, n):
   def get_last_n_chars(s, n):
    if n >= len(s):
        return s
    return s[-n:]

# Q3: Convert a string to all lower or all uppercase
def change_case(string, direction):
    if direction == "upper":
        return string.upper()
    elif direction == "lower":
        return string.lower()
    else:
        return "invalid choice: choose upper or lower"

# Q4: Get username or domain name from email
def parse_email(email, element):
    parts = email.split('@')
    if element == "username":
        return parts[0]
    elif element == "domain name":
        return parts[1]
    else:
        return "invalid choice: choose username or domain name"

# Q5: Clean up a messy price string
def clean_price(price_str):
    return float(price_str.strip().replace('$', '').replace(',', ''))

# Q6: Construct a message with string formatting for splitting a bill
def split_check(customer_name, total_check, fraction_owed):
    amount = total_check * fraction_owed
    return f"{customer_name} owes ${amount:.2f}"