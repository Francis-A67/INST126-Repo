# Test Results - M1_Conditionals
Run at: 2026-03-02 15:46:04
========================================

## Q1: is_even
----------------------------------------
SUCCESS: is_even(2) returned True
SUCCESS: is_even(1) returned False
SUCCESS: is_even(6) returned True
SUCCESS: is_even(23) returned False
SUCCESS: is_even(0) returned True
SUCCESS: is_even(-4) returned True
SUCCESS: is_even(-3) returned False

Congrats! All 7 test cases passed!

## Q2: speeding_ticket
----------------------------------------
SUCCESS: speeding_ticket(35, 55) returned "ok"
SUCCESS: speeding_ticket(55, 55) returned "ok"
SUCCESS: speeding_ticket(56, 55) returned "grace"
SUCCESS: speeding_ticket(62, 55) returned "grace"
SUCCESS: speeding_ticket(65, 55) returned "grace"
SUCCESS: speeding_ticket(66, 55) returned "ticket"
SUCCESS: speeding_ticket(73, 55) returned "ticket"
SUCCESS: speeding_ticket(56, 35) returned "ticket"
SUCCESS: speeding_ticket(34, 35) returned "ok"
SUCCESS: speeding_ticket(35, 35) returned "ok"
SUCCESS: speeding_ticket(45, 35) returned "grace"
SUCCESS: speeding_ticket(46, 35) returned "ticket"

Congrats! All 12 test cases passed!

## Q3: complex_boolean_numfilter
----------------------------------------
SUCCESS: complex_boolean_numfilter(1) returned False
SUCCESS: complex_boolean_numfilter(3) returned False
SUCCESS: complex_boolean_numfilter(5) returned True
SUCCESS: complex_boolean_numfilter(13) returned True
SUCCESS: complex_boolean_numfilter(57) returned True
SUCCESS: complex_boolean_numfilter(16) returned False
SUCCESS: complex_boolean_numfilter(-3) returned False
SUCCESS: complex_boolean_numfilter(73) returned False
SUCCESS: complex_boolean_numfilter(74) returned False
SUCCESS: complex_boolean_numfilter(71) returned True

Congrats! All 10 test cases passed!

## Q4: is_weekend
----------------------------------------
SUCCESS: is_weekend("Saturday") returned True
SUCCESS: is_weekend("Sunday") returned True
SUCCESS: is_weekend("Monday") returned False
SUCCESS: is_weekend("Tuesday") returned False
SUCCESS: is_weekend("Wednesday") returned False
SUCCESS: is_weekend("Thursday") returned False
SUCCESS: is_weekend("Friday") returned False

Congrats! All 7 test cases passed!

## Q5: can_register
----------------------------------------
SUCCESS: can_register(False, False) returned True
SUCCESS: can_register(True, False) returned False
SUCCESS: can_register(False, True) returned False
SUCCESS: can_register(True, True) returned False

Congrats! All 4 test cases passed!

## Q6: can_ride_rollercoaster
----------------------------------------
SUCCESS: can_ride_rollercoaster(50, False) returned True
SUCCESS: can_ride_rollercoaster(48, False) returned True
SUCCESS: can_ride_rollercoaster(60, False) returned True
SUCCESS: can_ride_rollercoaster(48, True) returned True
SUCCESS: can_ride_rollercoaster(40, True) returned True
SUCCESS: can_ride_rollercoaster(36, True) returned True
SUCCESS: can_ride_rollercoaster(47, True) returned True
SUCCESS: can_ride_rollercoaster(47, False) returned False
SUCCESS: can_ride_rollercoaster(40, False) returned False
SUCCESS: can_ride_rollercoaster(36, False) returned False
SUCCESS: can_ride_rollercoaster(35, True) returned False
SUCCESS: can_ride_rollercoaster(30, True) returned False
SUCCESS: can_ride_rollercoaster(35, False) returned False

Congrats! All 13 test cases passed!

## BONUS Q7: is_workday
----------------------------------------
SUCCESS: is_workday("Monday") returned True
SUCCESS: is_workday("Tuesday") returned True
SUCCESS: is_workday("Wednesday") returned True
SUCCESS: is_workday("Thursday") returned True
SUCCESS: is_workday("Friday") returned True
SUCCESS: is_workday("Saturday") returned False
SUCCESS: is_workday("Sunday") returned False

Congrats! All 7 test cases passed!

========================================
## SUMMARY
Total: 60 passed, 0 failed (out of 60 tests)

Excellent work! All tests passed!