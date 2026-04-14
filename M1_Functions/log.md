# Test Results - M1_Functions
Run at: 2026-01-22 15:08:50
========================================

## Q1: average
----------------------------------------
ERROR: average(3, 2) - Expected 2.5, got None
ERROR: average(4, 6) - Expected 5.0, got None
ERROR: average(2, 22) - Expected 12.0, got None
ERROR: average(0, 0) - Expected 0.0, got None
ERROR: average(10, 10) - Expected 10.0, got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q2: string_concat
----------------------------------------
ERROR: string_concat("abc", "bcd") - Expected "abcbcd", got "None"
ERROR: string_concat("ref", "fun") - Expected "reffun", got "None"
ERROR: string_concat("INST", "126") - Expected "INST126", got "None"
ERROR: string_concat("", "hello") - Expected "hello", got "None"
ERROR: string_concat("hello", "") - Expected "hello", got "None"

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q3: multiply
----------------------------------------
ERROR: multiply(2, 5) - Expected 10, got 2
ERROR: multiply(3, 4) - Expected 12, got 3
ERROR: multiply(7, 8) - Expected 56, got 7
SUCCESS: multiply(0, 5) returned 0
SUCCESS: multiply(1, 1) returned 1
ERROR: multiply(9, 9) - Expected 81, got 9

2 passed, 4 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q4: compute_tip
----------------------------------------
ERROR: compute_tip(24, 20) raised exception: name 'base' is not defined
ERROR: compute_tip(18, 23) raised exception: name 'base' is not defined
ERROR: compute_tip(15, 22) raised exception: name 'base' is not defined
ERROR: compute_tip(25, 132) raised exception: name 'base' is not defined
ERROR: compute_tip(100, 15) raised exception: name 'base' is not defined

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q5: square
----------------------------------------
ERROR: square(4) - Expected 16, got None
ERROR: square(7) - Expected 49, got None
ERROR: square(0) - Expected 0, got None
ERROR: square(1) - Expected 1, got None
ERROR: square(10) - Expected 100, got None
ERROR: square(-3) - Expected 9, got None

0 passed, 6 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q6a: double
----------------------------------------
ERROR: double(5) - Expected 10, got None
ERROR: double(3) - Expected 6, got None
ERROR: double(0) - Expected 0, got None
ERROR: double(-4) - Expected -8, got None
ERROR: double(100) - Expected 200, got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q6b: quadruple
----------------------------------------
ERROR: quadruple(5) - Expected 20, got None
ERROR: quadruple(3) - Expected 12, got None
ERROR: quadruple(0) - Expected 0, got None
ERROR: quadruple(-4) - Expected -16, got None
ERROR: quadruple(25) - Expected 100, got None

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 2 passed, 35 failed (out of 37 tests)

35 test(s) need attention. Review the errors above and update your solution.py file.