# Test Results - Problem 3: Email blocked user filter
Run at: 2026-03-01 20:54:31
========================================

## Problem 3: filter_emails
----------------------------------------
ERROR: filter_emails(['alice@example.com', 'bob@example.com'], ['bob']) - Expected list ['alice@example.com'], got None
ERROR: filter_emails(['charlie@example.com', 'david@example.com', 'eve@example.com'], ['charlie', 'eve']) - Expected list ['david@example.com'], got None
ERROR: filter_emails(['frank@example.com', 'grace@example.com'], []) - Expected list ['frank@example.com', 'grace@example.com'], got None
ERROR: filter_emails(['henry@example.com', 'ida@example.com'], ['henry', 'ida']) - Expected list [], got None
ERROR: filter_emails([], ['john']) - Expected list [], got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 0 passed, 5 failed (out of 5 tests)

5 test(s) need attention. Review the errors above and update your P3_solution.py file.