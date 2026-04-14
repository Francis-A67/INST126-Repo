# Problem 3: Email blocked user filter

Write a function `filter_emails` that takes a list of email addresses and a list of usernames to block, and filters out emails from blocked users.

**Inputs:**
- `emails` (`list`) - a list of email address strings
- `blocked_usernames` (`list`) - a list of usernames to block (NOTE: username only, NOT the whole email)

**Returns (two values):**
1. `clean_emails` (`list`) - a list of emails that are NOT from the blocked usernames
2. `output_msg` (`str`) - a message summarizing how many emails were screened, in this exact template: `"Screened out N email addresses from blocked users"` (where N is the number of emails screened out).

**Function to modify in `P3_solution.py`:**
```python
def filter_emails(emails, blocked_usernames):
```

**Example:**
```python
filter_emails(["joelchan@umd.edu", "firebrand@gmail.com"], ["firebrand"])
# should return:
# (["joelchan@umd.edu"], "Screened out 1 email addresses from blocked users")
```

**Assumptions:** You may assume that all usernames and blocked usernames are in the same (lowercase) case. See test cases for examples.

**Bonus (1 pt):** Write your code to be robust to different cases by normalizing strings before comparing them (e.g., so that `"FireBrand@gmail.com"` would still be caught by `"firebrand"` in the blocked list). Note: the provided test cases don't cover this — you'll need to write your own example test inputs in `P3_scratchpad.py` to verify your bonus implementation works.

See test cases in `P3_tests.py` for more examples.
