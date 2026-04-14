"""
INST126 PCE Module 1: Functions - Tests
=======================================
Run this file to test your solutions: python M1_Functions_tests.py
Results will be printed to the console and saved to log.md
"""

import os
from datetime import datetime
from M1_Functions_solution import (
    average,
    string_concat,
    multiply,
    compute_tip,
    square,
    double,
    quadruple,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_average():
    """Test Q1: Average of two numbers"""
    log("\n## Q1: average")
    log("-" * 40)

    cases = [
        {"params": (3, 2), "expected": 2.5},
        {"params": (4, 6), "expected": 5.0},
        {"params": (2, 22), "expected": 12.0},
        {"params": (0, 0), "expected": 0.0},
        {"params": (10, 10), "expected": 10.0},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x, y = case["params"]
        expected = case["expected"]
        try:
            result = average(x, y)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: average({x}, {y}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: average({x}, {y}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: average({x}, {y}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_string_concat():
    """Test Q2: String concatenation"""
    log("\n## Q2: string_concat")
    log("-" * 40)

    cases = [
        {"params": ("abc", "bcd"), "expected": "abcbcd"},
        {"params": ("ref", "fun"), "expected": "reffun"},
        {"params": ("INST", "126"), "expected": "INST126"},
        {"params": ("", "hello"), "expected": "hello"},
        {"params": ("hello", ""), "expected": "hello"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        s1, s2 = case["params"]
        expected = case["expected"]
        try:
            result = string_concat(s1, s2)
            assert result == expected, f"Expected \"{expected}\", got \"{result}\""
            log(f"SUCCESS: string_concat(\"{s1}\", \"{s2}\") returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: string_concat(\"{s1}\", \"{s2}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: string_concat(\"{s1}\", \"{s2}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_multiply():
    """Test Q3: Multiply two numbers"""
    log("\n## Q3: multiply")
    log("-" * 40)

    cases = [
        {"params": (2, 5), "expected": 10},
        {"params": (3, 4), "expected": 12},
        {"params": (7, 8), "expected": 56},
        {"params": (0, 5), "expected": 0},
        {"params": (1, 1), "expected": 1},
        {"params": (9, 9), "expected": 81},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x, y = case["params"]
        expected = case["expected"]
        try:
            result = multiply(x, y)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: multiply({x}, {y}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: multiply({x}, {y}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: multiply({x}, {y}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_compute_tip():
    """Test Q4: Compute tip amount"""
    log("\n## Q4: compute_tip")
    log("-" * 40)

    cases = [
        {"params": (24, 20), "expected": 4.8},
        {"params": (18, 23), "expected": 4.14},
        {"params": (15, 22), "expected": 3.3},
        {"params": (25, 132), "expected": 33.0},
        {"params": (100, 15), "expected": 15.0},
    ]

    passed = 0
    failed = 0

    for case in cases:
        base, percentage = case["params"]
        expected = case["expected"]
        try:
            result = compute_tip(base, percentage)
            assert result is not None, f"Expected {expected}, got None"
            assert abs(result - expected) < 0.001, f"Expected {expected}, got {result}"
            log(f"SUCCESS: compute_tip({base}, {percentage}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: compute_tip({base}, {percentage}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: compute_tip({base}, {percentage}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_square():
    """Test Q5: Square a number (missing return bug)"""
    log("\n## Q5: square")
    log("-" * 40)

    cases = [
        {"param": 4, "expected": 16},
        {"param": 7, "expected": 49},
        {"param": 0, "expected": 0},
        {"param": 1, "expected": 1},
        {"param": 10, "expected": 100},
        {"param": -3, "expected": 9},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x = case["param"]
        expected = case["expected"]
        try:
            result = square(x)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: square({x}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: square({x}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: square({x}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_double():
    """Test Q6a: Double a number"""
    log("\n## Q6a: double")
    log("-" * 40)

    cases = [
        {"param": 5, "expected": 10},
        {"param": 3, "expected": 6},
        {"param": 0, "expected": 0},
        {"param": -4, "expected": -8},
        {"param": 100, "expected": 200},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x = case["param"]
        expected = case["expected"]
        try:
            result = double(x)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: double({x}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: double({x}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: double({x}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_quadruple():
    """Test Q6b: Quadruple a number (by calling double twice)"""
    log("\n## Q6b: quadruple")
    log("-" * 40)

    cases = [
        {"param": 5, "expected": 20},
        {"param": 3, "expected": 12},
        {"param": 0, "expected": 0},
        {"param": -4, "expected": -16},
        {"param": 25, "expected": 100},
    ]

    passed = 0
    failed = 0

    for case in cases:
        x = case["param"]
        expected = case["expected"]
        try:
            result = quadruple(x)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: quadruple({x}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: quadruple({x}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: quadruple({x}) raised exception: {e}")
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
    log(f"# Test Results - M1_Functions")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_average,
        test_string_concat,
        test_multiply,
        test_compute_tip,
        test_square,
        test_double,
        test_quadruple,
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
