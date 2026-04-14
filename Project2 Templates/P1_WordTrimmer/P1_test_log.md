# Test Results - Problem 1: Word trimmer
Run at: 2026-03-29 20:30:17
========================================

## Problem 1: clean_words
----------------------------------------
ERROR: clean_words(['apple', 'banana', 'cat'], 6) - Expected list ['apple', 'banana', 'cat'], got None
ERROR: clean_words(['apple', 'banana', 'elephant'], 5) - Expected list ['apple', 'banan...', 'eleph...'], got None
ERROR: clean_words(['supercalifragilisticexpialidocious', 'hippopotamus', 'dandelion'], 3) - Expected list ['sup...', 'hip...', 'dan...'], got None
ERROR: clean_words(['a', 'bc', 'def'], 10) - Expected list ['a', 'bc', 'def'], got None
ERROR: clean_words([], 4) - Expected list [], got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 0 passed, 5 failed (out of 5 tests)

5 test(s) need attention. Review the errors above and update your P1_solution.py file.