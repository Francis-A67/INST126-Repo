"""
INST126 PCE Module 2: Lists - Tests
=====================================
Run this file to test your solutions: python M2_Lists_tests.py
Results will be printed to the console and saved to test_log.md

NOTE: Tests that compare lists check both the content AND the order of elements.
For example, [1, 2, 3] and [3, 2, 1] are NOT considered equal.
Make sure your functions return elements in the expected order.
"""

import os
from datetime import datetime
from M2_Lists_solution import (
    create_list,
    min_list_len,
    get_first_n,
    find_biggest,
    compute_range,
    get_nth_item,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_create_list():
    """Test Q1: Create a list"""
    log("\n## Q1: create_list")
    log("-" * 40)

    cases = [
        {"params": ["apples", 3, 3.0, [1, 2, 3]], "expected": ["apples", 3, 3.0, [1, 2, 3]]},
        {"params": ["oranges", 3, 9.0, [1, 2.0, "three"]], "expected": ["oranges", 3, 9.0, [1, 2.0, "three"]]},
        {"params": ["bananas", 3, 3.0, [1, 2, 3]], "expected": ["bananas", 3, 3.0, [1, 2, 3]]},
    ]

    passed = 0
    failed = 0

    for case in cases:
        p1, p2, p3, p4 = case["params"]
        expected = case["expected"]
        try:
            result = create_list(p1, p2, p3, p4)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: create_list({p1}, {p2}, {p3}, {p4}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: create_list({p1}, {p2}, {p3}, {p4}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: create_list({p1}, {p2}, {p3}, {p4}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_min_list_len():
    """Test Q2: Check if list has at least N items"""
    log("\n## Q2: min_list_len")
    log("-" * 40)

    cases = [
        {"params": [[1, 2, 3, 4, 5], 3], "expected": True},
        {"params": [[], 5], "expected": False},
        {"params": [[7, 8, 9], 2], "expected": True},
        {"params": [[10, 20, 30, 40, 50], 6], "expected": False},
        {"params": [[-1, -2, -3, -4], 4], "expected": True},
    ]

    passed = 0
    failed = 0

    for case in cases:
        input_list, min_length = case["params"]
        expected = case["expected"]
        try:
            result = min_list_len(input_list, min_length)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: min_list_len({input_list}, {min_length}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: min_list_len({input_list}, {min_length}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: min_list_len({input_list}, {min_length}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_get_first_n():
    """Test Q3: Get the first N items from a list"""
    log("\n## Q3: get_first_n")
    log("-" * 40)

    cases = [
        {"params": [[10, 20, 30, 40, 50], 3], "expected": [10, 20, 30]},
        {"params": [[10, 20], 5], "expected": [10, 20]},
        {"params": [["a", "b", "c", "d"], 2], "expected": ["a", "b"]},
        {"params": [[1, 2, 3], 0], "expected": []},
        {"params": [[], 3], "expected": []},
    ]

    passed = 0
    failed = 0

    for case in cases:
        items, n = case["params"]
        expected = case["expected"]
        try:
            result = get_first_n(items, n)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: get_first_n({items}, {n}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: get_first_n({items}, {n}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: get_first_n({items}, {n}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_find_biggest():
    """Test Q4: Find the biggest number in a list"""
    log("\n## Q4: find_biggest")
    log("-" * 40)

    cases = [
        {"params": [77, 68, 100, 95, 86, 82, 99], "expected": 100},
        {"params": [32, 76, 97, 54, 86], "expected": 97},
        {"params": [43, 88, 67, 77, 54, 91, 22], "expected": 91},
    ]

    passed = 0
    failed = 0

    for case in cases:
        nums = case["params"]
        expected = case["expected"]
        try:
            result = find_biggest(nums)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: find_biggest({nums}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: find_biggest({nums}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: find_biggest({nums}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_compute_range():
    """Test Q5: Compute the range of values in a list"""
    log("\n## Q5: compute_range")
    log("-" * 40)

    cases = [
        {"params": [7, 7, 7, 7], "expected": 0},
        {"params": [10, 20, 30, 40, 50], "expected": 40},
        {"params": [-5, -3, 0, 5, 8], "expected": 13},
        {"params": [100, 75, 150, 200], "expected": 125},
    ]

    passed = 0
    failed = 0

    for case in cases:
        numbers = case["params"]
        expected = case["expected"]
        try:
            result = compute_range(numbers)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: compute_range({numbers}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: compute_range({numbers}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: compute_range({numbers}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_get_nth_item():
    """Test Q6: Retrieve the nth item from a list"""
    log("\n## Q6: get_nth_item")
    log("-" * 40)

    cases = [
        {"params": [[1, 2, 3, 4, 5], 2], "expected": 3},
        {"params": [[], 0], "expected": "ERROR: list is not that long!"},
        {"params": [["a", "b", "c"], 1], "expected": "b"},
        {"params": [["x", "y", "z"], 3], "expected": "ERROR: list is not that long!"},
        {"params": [[10, 20, 30, 40], 3], "expected": 40},
    ]

    passed = 0
    failed = 0

    for case in cases:
        items, psn = case["params"]
        expected = case["expected"]
        try:
            result = get_nth_item(items, psn)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: get_nth_item({items}, {psn}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: get_nth_item({items}, {psn}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: get_nth_item({items}, {psn}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def write_log_file():
    """Write all test output to test_log.md"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "test_log.md")

    with open(log_path, "w") as f:
        f.write("\n".join(log_output))

    print(f"\n{'=' * 40}")
    print(f"Results saved to: test_log.md")


def main():
    """Run all tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log(f"# Test Results - M2_Lists")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_create_list,
        test_min_list_len,
        test_get_first_n,
        test_find_biggest,
        test_compute_range,
        test_get_nth_item,
    ]

    for test in tests:
        passed, failed = test()
        total_passed += passed
        total_failed += failed

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = total_passed + total_failed
    log(f"Total: {total_passed} passed, {total_failed} failed (out of {total_tests} tests)")

    if total_failed == 0:
        log("\nExcellent work! All tests passed!")
    else:
        log(f"\n{total_failed} test(s) need attention. Review the errors above and update your solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
