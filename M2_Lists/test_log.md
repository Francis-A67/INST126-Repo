# Test Results - M2_Lists
Run at: 2026-03-09 23:18:12
========================================

## Q1: create_list
----------------------------------------
SUCCESS: create_list(apples, 3, 3.0, [1, 2, 3]) returned ['apples', 3, 3.0, [1, 2, 3]]
SUCCESS: create_list(oranges, 3, 9.0, [1, 2.0, 'three']) returned ['oranges', 3, 9.0, [1, 2.0, 'three']]
SUCCESS: create_list(bananas, 3, 3.0, [1, 2, 3]) returned ['bananas', 3, 3.0, [1, 2, 3]]

Congrats! All 3 test cases passed!

## Q2: min_list_len
----------------------------------------
SUCCESS: min_list_len([1, 2, 3, 4, 5], 3) returned True
SUCCESS: min_list_len([], 5) returned False
SUCCESS: min_list_len([7, 8, 9], 2) returned True
SUCCESS: min_list_len([10, 20, 30, 40, 50], 6) returned False
SUCCESS: min_list_len([-1, -2, -3, -4], 4) returned True

Congrats! All 5 test cases passed!

## Q3: get_first_n
----------------------------------------
SUCCESS: get_first_n([10, 20, 30, 40, 50], 3) returned [10, 20, 30]
SUCCESS: get_first_n([10, 20], 5) returned [10, 20]
SUCCESS: get_first_n(['a', 'b', 'c', 'd'], 2) returned ['a', 'b']
SUCCESS: get_first_n([1, 2, 3], 0) returned []
SUCCESS: get_first_n([], 3) returned []

Congrats! All 5 test cases passed!

## Q4: find_biggest
----------------------------------------
SUCCESS: find_biggest([77, 68, 100, 95, 86, 82, 99]) returned 100
SUCCESS: find_biggest([32, 76, 97, 54, 86]) returned 97
SUCCESS: find_biggest([43, 88, 67, 77, 54, 91, 22]) returned 91

Congrats! All 3 test cases passed!

## Q5: compute_range
----------------------------------------
SUCCESS: compute_range([7, 7, 7, 7]) returned 0
SUCCESS: compute_range([10, 20, 30, 40, 50]) returned 40
SUCCESS: compute_range([-5, -3, 0, 5, 8]) returned 13
SUCCESS: compute_range([100, 75, 150, 200]) returned 125

Congrats! All 4 test cases passed!

## Q6: get_nth_item
----------------------------------------
SUCCESS: get_nth_item([1, 2, 3, 4, 5], 2) returned 3
SUCCESS: get_nth_item([], 0) returned ERROR: list is not that long!
SUCCESS: get_nth_item(['a', 'b', 'c'], 1) returned b
SUCCESS: get_nth_item(['x', 'y', 'z'], 3) returned ERROR: list is not that long!
SUCCESS: get_nth_item([10, 20, 30, 40], 3) returned 40

Congrats! All 5 test cases passed!

========================================
## SUMMARY
Total: 25 passed, 0 failed (out of 25 tests)

Excellent work! All tests passed!