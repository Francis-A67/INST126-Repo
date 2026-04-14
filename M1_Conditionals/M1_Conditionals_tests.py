"""
INST126 PCE Module 1: Conditionals - Tests
==========================================
Run this file to test your solutions: python M1_Conditionals_tests.py
Results will be printed to the console and saved to log.md
"""

import os
from datetime import datetime
from M1_Conditionals_solution import (
    is_even,
    speeding_ticket,
    complex_boolean_numfilter,
    is_weekend,
    can_register,
    can_ride_rollercoaster,
    is_workday,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_is_even():
    """Test Q1: Check if number is even"""
    log("\n## Q1: is_even")
    log("-" * 40)

    cases = [
        {"param": 2, "expected": True},
        {"param": 1, "expected": False},
        {"param": 6, "expected": True},
        {"param": 23, "expected": False},
        {"param": 0, "expected": True},
        {"param": -4, "expected": True},
        {"param": -3, "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        num = case["param"]
        expected = case["expected"]
        try:
            result = is_even(num)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: is_even({num}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: is_even({num}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: is_even({num}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_speeding_ticket():
    """Test Q2: Speeding ticket algorithm"""
    log("\n## Q2: speeding_ticket")
    log("-" * 40)

    cases = [
        {"params": (35, 55), "expected": "ok"},      # under limit
        {"params": (55, 55), "expected": "ok"},      # exactly at limit
        {"params": (56, 55), "expected": "grace"},   # 1 over
        {"params": (62, 55), "expected": "grace"},   # 7 over
        {"params": (65, 55), "expected": "grace"},   # exactly 10 over (boundary!)
        {"params": (66, 55), "expected": "ticket"},  # 11 over
        {"params": (73, 55), "expected": "ticket"},  # way over
        {"params": (56, 35), "expected": "ticket"},  # 21 over
        {"params": (34, 35), "expected": "ok"},      # under limit
        {"params": (35, 35), "expected": "ok"},      # exactly at limit
        {"params": (45, 35), "expected": "grace"},   # exactly 10 over (boundary!)
        {"params": (46, 35), "expected": "ticket"},  # 11 over
    ]

    passed = 0
    failed = 0

    for case in cases:
        speed, limit = case["params"]
        expected = case["expected"]
        try:
            result = speeding_ticket(speed, limit)
            assert result == expected, f"Expected \"{expected}\", got \"{result}\""
            log(f"SUCCESS: speeding_ticket({speed}, {limit}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: speeding_ticket({speed}, {limit}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: speeding_ticket({speed}, {limit}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_complex_boolean_numfilter():
    """Test Q3: Complex Boolean expression"""
    log("\n## Q3: complex_boolean_numfilter")
    log("-" * 40)

    cases = [
        {"param": 1, "expected": False},    # odd but not > 3
        {"param": 3, "expected": False},    # odd but not > 3
        {"param": 5, "expected": True},     # odd and > 3 and < 73
        {"param": 13, "expected": True},    # odd and > 3 and < 73
        {"param": 57, "expected": True},    # odd and > 3 and < 73
        {"param": 16, "expected": False},   # even
        {"param": -3, "expected": False},   # odd but not > 3
        {"param": 73, "expected": False},   # odd but not < 73
        {"param": 74, "expected": False},   # even and not < 73
        {"param": 71, "expected": True},    # odd and > 3 and < 73
    ]

    passed = 0
    failed = 0

    for case in cases:
        x = case["param"]
        expected = case["expected"]
        try:
            result = complex_boolean_numfilter(x)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: complex_boolean_numfilter({x}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: complex_boolean_numfilter({x}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: complex_boolean_numfilter({x}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_is_weekend():
    """Test Q4: Check if day is weekend (or operator)"""
    log("\n## Q4: is_weekend")
    log("-" * 40)

    cases = [
        {"param": "Saturday", "expected": True},
        {"param": "Sunday", "expected": True},
        {"param": "Monday", "expected": False},
        {"param": "Tuesday", "expected": False},
        {"param": "Wednesday", "expected": False},
        {"param": "Thursday", "expected": False},
        {"param": "Friday", "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        day = case["param"]
        expected = case["expected"]
        try:
            result = is_weekend(day)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: is_weekend(\"{day}\") returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: is_weekend(\"{day}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: is_weekend(\"{day}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_can_register():
    """Test Q5: Check if student can register (not operator)"""
    log("\n## Q5: can_register")
    log("-" * 40)

    cases = [
        {"params": (False, False), "expected": True},   # not full, not closed -> can register
        {"params": (True, False), "expected": False},   # full -> cannot register
        {"params": (False, True), "expected": False},   # closed -> cannot register
        {"params": (True, True), "expected": False},    # both full and closed -> cannot register
    ]

    passed = 0
    failed = 0

    for case in cases:
        is_full, is_closed = case["params"]
        expected = case["expected"]
        try:
            result = can_register(is_full, is_closed)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: can_register({is_full}, {is_closed}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: can_register({is_full}, {is_closed}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: can_register({is_full}, {is_closed}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_can_ride_rollercoaster():
    """Test Q6: Rollercoaster ride eligibility (compound and/or)"""
    log("\n## Q6: can_ride_rollercoaster")
    log("-" * 40)

    cases = [
        # Tall enough alone (>= 48)
        {"params": (50, False), "expected": True},
        {"params": (48, False), "expected": True},   # boundary: exactly 48
        {"params": (60, False), "expected": True},
        {"params": (48, True), "expected": True},    # tall enough, adult doesn't matter
        # With adult, meets minimum (>= 36)
        {"params": (40, True), "expected": True},
        {"params": (36, True), "expected": True},    # boundary: exactly 36 with adult
        {"params": (47, True), "expected": True},
        # Too short alone (< 48, no adult)
        {"params": (47, False), "expected": False},
        {"params": (40, False), "expected": False},
        {"params": (36, False), "expected": False},
        # Too short even with adult (< 36)
        {"params": (35, True), "expected": False},
        {"params": (30, True), "expected": False},
        {"params": (35, False), "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        height, with_adult = case["params"]
        expected = case["expected"]
        try:
            result = can_ride_rollercoaster(height, with_adult)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: can_ride_rollercoaster({height}, {with_adult}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: can_ride_rollercoaster({height}, {with_adult}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: can_ride_rollercoaster({height}, {with_adult}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_is_workday():
    """Test BONUS Q7: Check if day is a workday (not operator to negate)"""
    log("\n## BONUS Q7: is_workday")
    log("-" * 40)

    cases = [
        {"param": "Monday", "expected": True},
        {"param": "Tuesday", "expected": True},
        {"param": "Wednesday", "expected": True},
        {"param": "Thursday", "expected": True},
        {"param": "Friday", "expected": True},
        {"param": "Saturday", "expected": False},
        {"param": "Sunday", "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        day = case["param"]
        expected = case["expected"]
        try:
            result = is_workday(day)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: is_workday(\"{day}\") returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: is_workday(\"{day}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: is_workday(\"{day}\") raised exception: {e}")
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
    log(f"# Test Results - M1_Conditionals")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_is_even,
        test_speeding_ticket,
        test_complex_boolean_numfilter,
        test_is_weekend,
        test_can_register,
        test_can_ride_rollercoaster,
        test_is_workday,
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
