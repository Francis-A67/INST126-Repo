# Test Results - M1_Conditionals
Run at: 2026-01-19 14:02:50
========================================

## Q1: is_even
----------------------------------------
ERROR: is_even(2) - Expected True, got None
ERROR: is_even(1) - Expected False, got None
ERROR: is_even(6) - Expected True, got None
ERROR: is_even(23) - Expected False, got None
ERROR: is_even(0) - Expected True, got None
ERROR: is_even(-4) - Expected True, got None
ERROR: is_even(-3) - Expected False, got None

0 passed, 7 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q2: speeding_ticket
----------------------------------------
ERROR: speeding_ticket(35, 55) - Expected "ok", got "None"
ERROR: speeding_ticket(55, 55) - Expected "ok", got "None"
ERROR: speeding_ticket(56, 55) - Expected "grace", got "None"
ERROR: speeding_ticket(62, 55) - Expected "grace", got "None"
ERROR: speeding_ticket(65, 55) - Expected "grace", got "None"
ERROR: speeding_ticket(66, 55) - Expected "ticket", got "None"
ERROR: speeding_ticket(73, 55) - Expected "ticket", got "None"
ERROR: speeding_ticket(56, 35) - Expected "ticket", got "None"
ERROR: speeding_ticket(34, 35) - Expected "ok", got "None"
ERROR: speeding_ticket(35, 35) - Expected "ok", got "None"
ERROR: speeding_ticket(45, 35) - Expected "grace", got "None"
ERROR: speeding_ticket(46, 35) - Expected "ticket", got "None"

0 passed, 12 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q3: complex_boolean_numfilter
----------------------------------------
ERROR: complex_boolean_numfilter(1) - Expected False, got None
ERROR: complex_boolean_numfilter(3) - Expected False, got None
ERROR: complex_boolean_numfilter(5) - Expected True, got None
ERROR: complex_boolean_numfilter(13) - Expected True, got None
ERROR: complex_boolean_numfilter(57) - Expected True, got None
ERROR: complex_boolean_numfilter(16) - Expected False, got None
ERROR: complex_boolean_numfilter(-3) - Expected False, got None
ERROR: complex_boolean_numfilter(73) - Expected False, got None
ERROR: complex_boolean_numfilter(74) - Expected False, got None
ERROR: complex_boolean_numfilter(71) - Expected True, got None

0 passed, 10 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q4: is_weekend
----------------------------------------
ERROR: is_weekend("Saturday") - Expected True, got None
ERROR: is_weekend("Sunday") - Expected True, got None
ERROR: is_weekend("Monday") - Expected False, got None
ERROR: is_weekend("Tuesday") - Expected False, got None
ERROR: is_weekend("Wednesday") - Expected False, got None
ERROR: is_weekend("Thursday") - Expected False, got None
ERROR: is_weekend("Friday") - Expected False, got None

0 passed, 7 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q5: can_register
----------------------------------------
ERROR: can_register(False, False) - Expected True, got None
ERROR: can_register(True, False) - Expected False, got None
ERROR: can_register(False, True) - Expected False, got None
ERROR: can_register(True, True) - Expected False, got None

0 passed, 4 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Q6: can_ride_rollercoaster
----------------------------------------
ERROR: can_ride_rollercoaster(50, False) - Expected True, got None
ERROR: can_ride_rollercoaster(48, False) - Expected True, got None
ERROR: can_ride_rollercoaster(60, False) - Expected True, got None
ERROR: can_ride_rollercoaster(48, True) - Expected True, got None
ERROR: can_ride_rollercoaster(40, True) - Expected True, got None
ERROR: can_ride_rollercoaster(36, True) - Expected True, got None
ERROR: can_ride_rollercoaster(47, True) - Expected True, got None
ERROR: can_ride_rollercoaster(47, False) - Expected False, got None
ERROR: can_ride_rollercoaster(40, False) - Expected False, got None
ERROR: can_ride_rollercoaster(36, False) - Expected False, got None
ERROR: can_ride_rollercoaster(35, True) - Expected False, got None
ERROR: can_ride_rollercoaster(30, True) - Expected False, got None
ERROR: can_ride_rollercoaster(35, False) - Expected False, got None

0 passed, 13 failed.
(If you see 'got None', the function may not be returning a value yet.)

## BONUS Q7: is_workday
----------------------------------------
ERROR: is_workday("Monday") - Expected True, got None
ERROR: is_workday("Tuesday") - Expected True, got None
ERROR: is_workday("Wednesday") - Expected True, got None
ERROR: is_workday("Thursday") - Expected True, got None
ERROR: is_workday("Friday") - Expected True, got None
ERROR: is_workday("Saturday") - Expected False, got None
ERROR: is_workday("Sunday") - Expected False, got None

0 passed, 7 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 0 passed, 60 failed (out of 60 tests)

60 test(s) need attention. Review the errors above and update your solution.py file.