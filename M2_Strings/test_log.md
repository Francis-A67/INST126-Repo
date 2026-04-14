# Test Results - M2_Strings
Run at: 2026-03-01 20:48:31
========================================

## Q1: index_string
----------------------------------------
ERROR: index_string("hello", 2) - Expected l, got None
ERROR: index_string("python", 6) - Expected ERROR: string is not that long!, got None
ERROR: index_string("abc", 0) - Expected a, got None
ERROR: index_string("hello", 4) - Expected o, got None
ERROR: index_string("world", 4) - Expected d, got None
ERROR: index_string("", 0) - Expected ERROR: string is not that long!, got None

0 passed, 6 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q2: get_last_n_chars
----------------------------------------
ERROR: get_last_n_chars("hello", 3) - Expected 'llo', got 'None'
ERROR: get_last_n_chars("hi", 5) - Expected 'hi', got 'None'
ERROR: get_last_n_chars("python", 1) - Expected 'n', got 'None'
ERROR: get_last_n_chars("abcdef", 4) - Expected 'cdef', got 'None'
ERROR: get_last_n_chars("x", 1) - Expected 'x', got 'None'

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q3: change_case
----------------------------------------
ERROR: change_case("hello", "upper") - Expected HELLO, got None
ERROR: change_case("yEs", "lower") - Expected yes, got None
ERROR: change_case("BRIDGE", "lower") - Expected bridge, got None
ERROR: change_case("hoUSE", "upper") - Expected HOUSE, got None
ERROR: change_case("BRIDGE", "upper") - Expected BRIDGE, got None
ERROR: change_case("hello", "sideways") - Expected invalid choice: choose upper or lower, got None

0 passed, 6 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q4: parse_email
----------------------------------------
ERROR: parse_email("joelchan@umd.edu", "domain name") - Expected umd.edu, got None
ERROR: parse_email("user@example.com", "username") - Expected user, got None
ERROR: parse_email("user@example.com", "domain name") - Expected example.com, got None
ERROR: parse_email("john.doe@gmail.com", "username") - Expected john.doe, got None
ERROR: parse_email("user@domain.co.uk", "domain name") - Expected domain.co.uk, got None
ERROR: parse_email("user123@example.org", "username") - Expected user123, got None
ERROR: parse_email("user@example.com", "password") - Expected invalid choice: choose username or domain name, got None

0 passed, 7 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q5: clean_price
----------------------------------------
ERROR: clean_price("$1,234.56") - Expected 1234.56, got None
ERROR: clean_price("  $50  ") - Expected 50.0, got None
ERROR: clean_price("$0.99") - Expected 0.99, got None
ERROR: clean_price("  $10,000  ") - Expected 10000.0, got None
ERROR: clean_price("$7") - Expected 7.0, got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q6: split_check
----------------------------------------
ERROR: split_check("joel", 32.5, 0.25) - Expected 'joel owes $8.12', got None
ERROR: split_check("sarah", 21.5, 0.13) - Expected 'sarah owes $2.79', got None
ERROR: split_check("rk", 2.5, 0.79) - Expected 'rk owes $1.98', got None
ERROR: split_check("samar", 7.22, 0.28) - Expected 'samar owes $2.02', got None
ERROR: split_check("joel", 102.8, 0.35) - Expected 'joel owes $35.98', got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 0 passed, 34 failed (out of 34 tests)

34 test(s) need attention. Review the errors above and update your solution.py file.