"""
INST126 PCE Module 2: Strings - Tests
=======================================
Run this file to test your solutions: python M2_Strings_tests.py
Results will be printed to the console and saved to test_log.md
"""

import os
from datetime import datetime
from M2_Strings_solution import (
    index_string,
    get_last_n_chars,
    change_case,
    parse_email,
    clean_price,
    split_check,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_index_string():
    """Test Q1: Grab a character at a given position in a string"""
    log("\n## Q1: index_string")
    log("-" * 40)

    cases = [
        {"params": ["hello", 2], "expected": "l"},
        {"params": ["python", 6], "expected": "ERROR: string is not that long!"},
        {"params": ["abc", 0], "expected": "a"},
        {"params": ["hello", 4], "expected": "o"},
        {"params": ["world", 4], "expected": "d"},
        {"params": ["", 0], "expected": "ERROR: string is not that long!"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        s, psn = case["params"]
        expected = case["expected"]
        try:
            result = index_string(s, psn)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: index_string(\"{s}\", {psn}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: index_string(\"{s}\", {psn}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: index_string(\"{s}\", {psn}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_get_last_n_chars():
    """Test Q2: Get the last N characters of a string"""
    log("\n## Q2: get_last_n_chars")
    log("-" * 40)

    cases = [
        {"params": ["hello", 3], "expected": "llo"},
        {"params": ["hi", 5], "expected": "hi"},
        {"params": ["python", 1], "expected": "n"},
        {"params": ["abcdef", 4], "expected": "cdef"},
        {"params": ["x", 1], "expected": "x"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        s, n = case["params"]
        expected = case["expected"]
        try:
            result = get_last_n_chars(s, n)
            assert result == expected, f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: get_last_n_chars(\"{s}\", {n}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: get_last_n_chars(\"{s}\", {n}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: get_last_n_chars(\"{s}\", {n}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_change_case():
    """Test Q3: Convert a string to all lower or all uppercase"""
    log("\n## Q3: change_case")
    log("-" * 40)

    cases = [
        {"params": ["hello", "upper"], "expected": "HELLO"},
        {"params": ["yEs", "lower"], "expected": "yes"},
        {"params": ["BRIDGE", "lower"], "expected": "bridge"},
        {"params": ["hoUSE", "upper"], "expected": "HOUSE"},
        {"params": ["BRIDGE", "upper"], "expected": "BRIDGE"},
        {"params": ["hello", "sideways"], "expected": "invalid choice: choose upper or lower"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        string, direction = case["params"]
        expected = case["expected"]
        try:
            result = change_case(string, direction)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: change_case(\"{string}\", \"{direction}\") returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: change_case(\"{string}\", \"{direction}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: change_case(\"{string}\", \"{direction}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_parse_email():
    """Test Q4: Get username or domain name from email"""
    log("\n## Q4: parse_email")
    log("-" * 40)

    cases = [
        {"params": ["joelchan@umd.edu", "domain name"], "expected": "umd.edu"},
        {"params": ["user@example.com", "username"], "expected": "user"},
        {"params": ["user@example.com", "domain name"], "expected": "example.com"},
        {"params": ["john.doe@gmail.com", "username"], "expected": "john.doe"},
        {"params": ["user@domain.co.uk", "domain name"], "expected": "domain.co.uk"},
        {"params": ["user123@example.org", "username"], "expected": "user123"},
        {"params": ["user@example.com", "password"], "expected": "invalid choice: choose username or domain name"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        email, element = case["params"]
        expected = case["expected"]
        try:
            result = parse_email(email, element)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: parse_email(\"{email}\", \"{element}\") returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: parse_email(\"{email}\", \"{element}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: parse_email(\"{email}\", \"{element}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_clean_price():
    """Test Q5: Clean up a messy price string"""
    log("\n## Q5: clean_price")
    log("-" * 40)

    cases = [
        {"params": "$1,234.56", "expected": 1234.56},
        {"params": "  $50  ", "expected": 50.0},
        {"params": "$0.99", "expected": 0.99},
        {"params": "  $10,000  ", "expected": 10000.0},
        {"params": "$7", "expected": 7.0},
    ]

    passed = 0
    failed = 0

    for case in cases:
        price_str = case["params"]
        expected = case["expected"]
        try:
            result = clean_price(price_str)
            assert result is not None, f"Expected {expected}, got None"
            assert abs(result - expected) < 0.001, f"Expected {expected}, got {result}"
            log(f"SUCCESS: clean_price(\"{price_str}\") returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: clean_price(\"{price_str}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: clean_price(\"{price_str}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_split_check():
    """Test Q6: Construct a message with string formatting for splitting a bill"""
    log("\n## Q6: split_check")
    log("-" * 40)

    cases = [
        {"params": ["joel", 32.5, 0.25], "expected": "joel owes $8.12"},
        {"params": ["sarah", 21.5, 0.13], "expected": "sarah owes $2.79"},
        {"params": ["rk", 2.5, 0.79], "expected": "rk owes $1.98"},
        {"params": ["samar", 7.22, 0.28], "expected": "samar owes $2.02"},
        {"params": ["joel", 102.8, 0.35], "expected": "joel owes $35.98"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        customer_name, total_check, fraction_owed = case["params"]
        expected = case["expected"]
        try:
            result = split_check(customer_name, total_check, fraction_owed)
            assert result is not None, f"Expected '{expected}', got None"
            assert result.lower() == expected.lower(), f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: split_check(\"{customer_name}\", {total_check}, {fraction_owed}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: split_check(\"{customer_name}\", {total_check}, {fraction_owed}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: split_check(\"{customer_name}\", {total_check}, {fraction_owed}) raised exception: {e}")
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
    log(f"# Test Results - M2_Strings")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_index_string,
        test_get_last_n_chars,
        test_change_case,
        test_parse_email,
        test_clean_price,
        test_split_check,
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
