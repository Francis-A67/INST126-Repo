"""
INST126 PCE Module 1: Variables and Expressions - Tests
=======================================================
Run this file to test your solutions: python M1_VariablesExpressions_tests.py
Results will be printed to the console and saved to log.md
"""

import os
from datetime import datetime
from M1_VariablesExpressions_solution import (
    addition_function,
    extend_string,
    decrement_number,
    string_math,
    is_even,
    compute_total_cost,
    is_passing_grade,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_addition_function():
    """Test Q1: Add two numbers"""
    log("\n## Q1: addition_function")
    log("-" * 40)

    cases = [
        {"params": (1, 2), "expected": 3},
        {"params": (2, 2), "expected": 4},
        {"params": (0, 0), "expected": 0},
        {"params": (0, 1), "expected": 1},
        {"params": (1, 0), "expected": 1},
        {"params": (0, -1), "expected": -1},
        {"params": (-1, 0), "expected": -1},
        {"params": (-1, -1), "expected": -2},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x, y = case["params"]
        expected = case["expected"]
        try:
            result = addition_function(x, y)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: addition_function({x}, {y}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: addition_function({x}, {y}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: addition_function({x}, {y}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_extend_string():
    """Test Q2: Extend string by one character"""
    log("\n## Q2: extend_string")
    log("-" * 40)

    cases = [
        {"param": "hello", "expected_len": 6},
        {"param": "funniest", "expected_len": 9},
        {"param": "bag", "expected_len": 4},
        {"param": "a", "expected_len": 2},
        {"param": "", "expected_len": 1},
    ]

    passed = 0
    failed = 0

    for case in cases:
        s = case["param"]
        expected_len = case["expected_len"]
        try:
            result = extend_string(s)
            if result is None:
                raise AssertionError(f"Expected string of length {expected_len}, got None")
            result_len = len(result)
            assert result_len == expected_len, f"Expected length {expected_len}, got length {result_len}"
            log(f"SUCCESS: extend_string(\"{s}\") returned string of length {result_len}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: extend_string(\"{s}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: extend_string(\"{s}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_decrement_number():
    """Test Q3: Decrement number by amount"""
    log("\n## Q3: decrement_number")
    log("-" * 40)

    cases = [
        {"params": (1, 1), "expected": 0},
        {"params": (2, 3), "expected": -1},
        {"params": (4, 3), "expected": 1},
        {"params": (10, 2), "expected": 8},
        {"params": (1, 0), "expected": 1},
    ]

    passed = 0
    failed = 0

    for case in cases:
        input_num, amount = case["params"]
        expected = case["expected"]
        try:
            result = decrement_number(input_num, amount)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: decrement_number({input_num}, {amount}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: decrement_number({input_num}, {amount}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: decrement_number({input_num}, {amount}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_string_math():
    """Test Q4: Add numbers represented as strings"""
    log("\n## Q4: string_math")
    log("-" * 40)

    cases = [
        {"params": ("1", "5"), "expected": 6},
        {"params": ("1", "3"), "expected": 4},
        {"params": ("10", "23"), "expected": 33},
        {"params": ("0", "0"), "expected": 0},
        {"params": ("0", "1"), "expected": 1},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x, y = case["params"]
        expected = case["expected"]
        try:
            result = string_math(x, y)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: string_math(\"{x}\", \"{y}\") returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: string_math(\"{x}\", \"{y}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: string_math(\"{x}\", \"{y}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_is_even():
    """Test Q5: Check if a number is even"""
    log("\n## Q5: is_even")
    log("-" * 40)

    cases = [
        {"param": 0, "expected": True},
        {"param": 1, "expected": False},
        {"param": 2, "expected": True},
        {"param": 3, "expected": False},
        {"param": 4, "expected": True},
        {"param": 10, "expected": True},
        {"param": 15, "expected": False},
        {"param": -2, "expected": True},
        {"param": -3, "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        n = case["param"]
        expected = case["expected"]
        try:
            result = is_even(n)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: is_even({n}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: is_even({n}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: is_even({n}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_compute_total_cost():
    """Test Q6: Compute total cost with tax"""
    log("\n## Q6: compute_total_cost")
    log("-" * 40)

    cases = [
        {"params": (10, 2, 0.05), "expected": 21.0},
        {"params": (10, 1, 0.10), "expected": 11.0},
        {"params": (5, 4, 0.06), "expected": 21.2},
        {"params": (100, 1, 0.0), "expected": 100.0},
        {"params": (0, 5, 0.10), "expected": 0.0},
        {"params": (25, 3, 0.08), "expected": 81.0},
    ]

    passed = 0
    failed = 0

    for case in cases:
        price, quantity, tax_rate = case["params"]
        expected = case["expected"]
        try:
            result = compute_total_cost(price, quantity, tax_rate)
            assert result is not None, f"Expected {expected}, got None"
            assert abs(result - expected) < 0.001, f"Expected {expected}, got {result}"
            log(f"SUCCESS: compute_total_cost({price}, {quantity}, {tax_rate}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: compute_total_cost({price}, {quantity}, {tax_rate}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: compute_total_cost({price}, {quantity}, {tax_rate}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_is_passing_grade():
    """Test Q7: Check if a score is a passing grade"""
    log("\n## Q7: is_passing_grade")
    log("-" * 40)

    cases = [
        {"param": 100, "expected": True},
        {"param": 75, "expected": True},
        {"param": 60, "expected": True},
        {"param": 59, "expected": False},
        {"param": 0, "expected": False},
        {"param": 59.9, "expected": False},
        {"param": 60.0, "expected": True},
    ]

    passed = 0
    failed = 0

    for case in cases:
        score = case["param"]
        expected = case["expected"]
        try:
            result = is_passing_grade(score)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: is_passing_grade({score}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: is_passing_grade({score}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: is_passing_grade({score}) raised exception: {e}")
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
    log(f"# Test Results - M1_VariablesExpressions")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_addition_function,
        test_extend_string,
        test_decrement_number,
        test_string_math,
        test_is_even,
        test_compute_total_cost,
        test_is_passing_grade,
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
