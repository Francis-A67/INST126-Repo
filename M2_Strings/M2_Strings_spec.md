# Programming Component Exercise Module 2: Strings

## Overview

In this assignment, you will practice working with strings — indexing, changing case, splitting, and formatting.

**Files in this folder:**
- `M2_Strings_spec.md` - This file (instructions)
- `M2_Strings_solution.py` - Your solution code (edit this file)
- `M2_Strings_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M2_Strings_solution.py` to fill in the stub functions
3. **Save** `M2_Strings_solution.py`, then run `python M2_Strings_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Common gotchas:**
- **No output from `solution.py`?** That's expected — it only *defines* your functions, it doesn't call them. To test your functions, save `solution.py` and then run `tests.py`, which imports and calls your functions. If you want to experiment interactively, use `scratchpad.py`.
- **Don't rename files or functions.** Do not change the filename for `solution.py` or the function names in it — the tests rely on these exact names to work correctly.

---

## Q1: Grab a character at a given position in a string

The goal of this function is to safely retrieve a character at a given position in a string, returning an error message if the position is out of bounds.

Fill in the function body of `index_string` that takes a string (`s`) and an index position (`psn`, an int >= 0), and returns the character at that position in the string. If the position is past the end of the string (i.e., there is no character at that index), return the exact error message `"ERROR: string is not that long!"`.

**REMEMBER**: string matching is extremely precise — if your output looks right to you but it's failing the test cases, look carefully and make sure it is exactly the same! For instance, `"ERROR: string is not that long!"` and `"ERROR: string is not that long! "` are *not* the same string (the 2nd string has an extra space character at the end).

**Function to modify in `M2_Strings_solution.py`:**
```python
def index_string(s, psn):
```

**Example test inputs and correct outputs:**
```python
index_string("hello", 1)   # should return "e"
index_string("funny", 7)   # should return "ERROR: string is not that long!"
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Strings_tests.py` under the name `test_index_string`.

---

## Q2: Get the last N characters of a string

The goal of this function is to extract a substring from the end of a string, using slicing.

Fill in the function body of `get_last_n_chars` that takes a string (`s`) and a number (`n`, an int), and returns a new string containing only the last `n` characters. If `n` is greater than or equal to the length of the string, return the entire string.

*Hint: recall that you can use negative indexing with slicing, e.g., `s[-3:]` gets the last 3 characters.*

**Function to modify in `M2_Strings_solution.py`:**
```python
def get_last_n_chars(s, n):
```

**Example test inputs and correct outputs:**
```python
get_last_n_chars("hello", 3)   # should return "llo"
get_last_n_chars("hi", 5)      # should return "hi" (string is shorter than n)
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Strings_tests.py` under the name `test_get_last_n_chars`.

---

## Q3: Convert a string to all lower or all uppercase

The goal of this function is to change the case of a string based on a direction parameter.

Fill in the function body of `change_case` that takes a string (`string`) and a direction (`direction`, either `"lower"` or `"upper"`), and returns the string converted to the specified case. If `direction` is something other than `"lower"` or `"upper"`, return the message `"invalid choice: choose upper or lower"`.

**Function to modify in `M2_Strings_solution.py`:**
```python
def change_case(string, direction):
```

**Example test inputs and correct outputs:**
```python
change_case("Hello", "upper")     # should return "HELLO"
change_case("Hello", "lower")     # should return "hello"
change_case("Hello", "sideways")  # should return "invalid choice: choose upper or lower"
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Strings_tests.py` under the name `test_change_case`.

---

## Q4: Get username or domain name from email

The goal of this function is to parse an email address and extract either the username or the domain name.

Fill in the function body of `parse_email` that takes an email address (`email`, a string like `"joelchan@umd.edu"`) and an element to extract (`element`, either `"username"` or `"domain name"`). The function should return either the username (the part before the `@`) or the domain name (the part after the `@`). If `element` is something other than `"username"` or `"domain name"`, the function should return the message `"invalid choice: choose username or domain name"`.

*Hint: This relies on the split pattern we discussed in class.*

*Hint: also, remember that spaces are also strings! so `"James"` is not the same as `" James"`*

**Function to modify in `M2_Strings_solution.py`:**
```python
def parse_email(email, element):
```

**Example test inputs and correct outputs:**
```python
parse_email("joelchan@umd.edu", "username")     # should return "joelchan"
parse_email("joelchan@umd.edu", "domain name")  # should return "umd.edu"
parse_email("joelchan@umd.edu", "password")     # should return "invalid choice: choose username or domain name"
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Strings_tests.py` under the name `test_parse_email`.

---

## Q5: Clean up a messy price string

The goal of this function is to take a "messy" price string and clean it up into a number, using string methods like `.replace()` and `.strip()`.

Fill in the function body of `clean_price` that takes a string (`price_str`) that may contain a dollar sign (`$`), commas, and/or leading/trailing whitespace, and returns the price as a `float`.

Your program should:
1. Remove any leading/trailing whitespace (using `.strip()`)
2. Remove the `$` character (using `.replace()`)
3. Remove any commas (using `.replace()`)
4. Convert the cleaned string to a `float` and return it

*You can assume the input is always a valid number once the `$`, commas, and whitespace are removed — no need to handle errors from the conversion step.*

*Hint: remember that string methods return a **new** string — they don't modify the original. You can chain them together or save intermediate results.*

**Function to modify in `M2_Strings_solution.py`:**
```python
def clean_price(price_str):
```

**Example test inputs and correct outputs:**
```python
clean_price("$1,234.56")   # should return 1234.56
clean_price("  $50  ")     # should return 50.0
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Strings_tests.py` under the name `test_clean_price`.

---

## Q6: Construct a message with string formatting for splitting a bill

The goal of this function is to compute a customer's share of a bill and return a formatted message.

Fill in the function body of `split_check` that takes three parameters:
- `customer_name` (`str`) - the name of the customer
- `total_check` (`float`) - the total amount owed for the whole table
- `fraction_owed` (`float`) - the fraction of the total check owed by the customer (a float between 0 and 1, e.g., `0.2` for 20%)

Your program should:
1. Compute the amount owed (`total_check * fraction_owed`)
2. Construct and return a message in the format: `"(customer_name) owes $(amount_owed)"`, with the amount formatted to 2 decimal places

Note that sometimes the result will be more than 2 decimal places; even in those cases, your resulting message should only display 2 decimal places.

**Function to modify in `M2_Strings_solution.py`:**
```python
def split_check(customer_name, total_check, fraction_owed):
```

**Example test inputs and correct outputs:**
```python
split_check("Joel", 32.50, 0.25)  # should return "Joel owes $8.12"
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Strings_tests.py` under the name `test_split_check`.
