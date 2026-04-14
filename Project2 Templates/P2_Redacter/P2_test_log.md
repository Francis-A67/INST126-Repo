# Test Results - Problem 2: Sensitive word redacter
Run at: 2026-03-01 20:54:31
========================================

## Problem 2: sensitive_word_redacter
----------------------------------------
ERROR: sensitive_word_redacter(['she', 'sells', 'sea-shells', 'on', 'the', 'sea-shore', 'she', 'sells'], ['she', 'sea-shells']) - Expected list ['REDACTED', 'sells', 'REDACTED', 'on', 'the', 'sea-shore', 'REDACTED', 'sells'], got None
ERROR: sensitive_word_redacter(['hello', 'world', 'this', 'is', 'a', 'test'], ['foo', 'bar']) - Expected list ['hello', 'world', 'this', 'is', 'a', 'test'], got None
ERROR: sensitive_word_redacter(['she', 'sells', 'sea-shells'], ['she', 'sells', 'sea-shells']) - Expected list ['REDACTED', 'REDACTED', 'REDACTED'], got None
ERROR: sensitive_word_redacter(['she', 'sells', 'seashells', 'seashells'], ['seashells', 'sells']) - Expected list ['she', 'REDACTED', 'REDACTED', 'REDACTED'], got None

0 passed, 4 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 0 passed, 4 failed (out of 4 tests)

4 test(s) need attention. Review the errors above and update your P2_solution.py file.