"""
INST126 PCE Module 2: Iteration - Tests
========================================
Run this file to test your solutions: python M2_Iteration_tests.py
Results will be printed to the console and saved to test_log.md

NOTE: Tests that compare lists check both the content AND the order of elements.
For example, [1, 2, 3] and [3, 2, 1] are NOT considered equal.
Make sure your functions return elements in the expected order.
"""

import os
from datetime import datetime
from M2_Iteration_solution import (
    accelerate_to_target_speed,
    transform_numbers,
    findEven,
    countOdd,
    combine_names_scores,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_accelerate_to_target_speed():
    """Test Q1: Speed up a car until it is at least a minimum speed"""
    log("\n## Q1: accelerate_to_target_speed")
    log("-" * 40)

    cases = [
        {"params": (32, 45), "expected": 45},
        {"params": (55, 62), "expected": 62},
        {"params": (67, 60), "expected": 67},
    ]

    passed = 0
    failed = 0

    for case in cases:
        current_speed, min_speed = case["params"]
        expected = case["expected"]
        try:
            result = accelerate_to_target_speed(current_speed, min_speed)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: accelerate_to_target_speed({current_speed}, {min_speed}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: accelerate_to_target_speed({current_speed}, {min_speed}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: accelerate_to_target_speed({current_speed}, {min_speed}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_transform_numbers():
    """Test Q2: Transform data in a list"""
    log("\n## Q2: transform_numbers")
    log("-" * 40)

    cases = [
        {"params": ([1, 2, 3, 4, 5], 5), "expected": [5, 10, 15, 20, 25]},
        {"params": ([1, 2, 3, 4], 4), "expected": [4, 8, 12, 16]},
        {"params": ([2, 4, 6], 3), "expected": [6, 12, 18]},
    ]

    passed = 0
    failed = 0

    for case in cases:
        nums, multiplier = case["params"]
        expected = case["expected"]
        try:
            result = transform_numbers(nums, multiplier)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: transform_numbers({nums}, {multiplier}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: transform_numbers({nums}, {multiplier}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: transform_numbers({nums}, {multiplier}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_findEven():
    """Test Q3: Filter a list for even numbers"""
    log("\n## Q3: findEven")
    log("-" * 40)

    cases = [
        {"params": [1, 3, 4, 6, 8, 10], "expected": [4, 6, 8, 10]},
        {"params": [1, 3, 5, 7, 9], "expected": []},
        {"params": [2, 5, 67, 89, 44], "expected": [2, 44]},
    ]

    passed = 0
    failed = 0

    for case in cases:
        nums = case["params"]
        expected = case["expected"]
        try:
            result = findEven(nums)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: findEven({nums}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: findEven({nums}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: findEven({nums}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_countOdd():
    """Test Q4: Count odd numbers in a list"""
    log("\n## Q4: countOdd")
    log("-" * 40)

    cases = [
        {"params": [1, 3, 4, 6, 8, 10], "expected": 2},
        {"params": [1, 3, 5, 7, 9], "expected": 5},
        {"params": [2, 4, 66, 88, 44], "expected": 0},
    ]

    passed = 0
    failed = 0

    for case in cases:
        nums = case["params"]
        expected = case["expected"]
        try:
            result = countOdd(nums)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: countOdd({nums}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: countOdd({nums}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: countOdd({nums}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_combine_names_scores():
    """Test Q5: Combine two parallel lists into one"""
    log("\n## Q5: combine_names_scores")
    log("-" * 40)

    cases = [
        {"params": [["Alice", "Bob"], [95, 87]], "expected": [["Alice", 95], ["Bob", 87]]},
        {"params": [["Zara"], [100]], "expected": [["Zara", 100]]},
        {"params": [["Jo", "Sam", "Lee"], [80, 92, 75]], "expected": [["Jo", 80], ["Sam", 92], ["Lee", 75]]},
        {"params": [[], []], "expected": []},
    ]

    passed = 0
    failed = 0

    for case in cases:
        names, scores = case["params"]
        expected = case["expected"]
        try:
            result = combine_names_scores(names, scores)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: combine_names_scores({names}, {scores}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: combine_names_scores({names}, {scores}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: combine_names_scores({names}, {scores}) raised exception: {e}")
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
    log(f"# Test Results - M2_Iteration")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_accelerate_to_target_speed,
        test_transform_numbers,
        test_findEven,
        test_countOdd,
        test_combine_names_scores,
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
