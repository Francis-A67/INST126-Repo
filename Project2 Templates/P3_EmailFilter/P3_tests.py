"""
Project 2 - Problem 3: Email blocked user filter - Tests
==========================================================
Run this file to test your solution: python P3_tests.py
Results will be printed to the console and saved to P3_test_log.md

NOTE: Tests that compare lists check both the content AND the order of elements.
For example, [1, 2, 3] and [3, 2, 1] are NOT considered equal.
Make sure your function returns elements in the expected order.
"""

import os
from datetime import datetime
from P3_solution import filter_emails

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_filter_emails():
    """Test Problem 3: Email blocked user filter"""
    log("\n## Problem 3: filter_emails")
    log("-" * 40)

    cases = [
        {
            "params": [["alice@example.com", "bob@example.com"], ["bob"]],
            "expected_list": ["alice@example.com"],
            "expected_msg": "Screened out 1 email addresses from blocked users",
        },
        {
            "params": [["charlie@example.com", "david@example.com", "eve@example.com"], ["charlie", "eve"]],
            "expected_list": ["david@example.com"],
            "expected_msg": "Screened out 2 email addresses from blocked users",
        },
        {
            "params": [["frank@example.com", "grace@example.com"], []],
            "expected_list": ["frank@example.com", "grace@example.com"],
            "expected_msg": "Screened out 0 email addresses from blocked users",
        },
        {
            "params": [["henry@example.com", "ida@example.com"], ["henry", "ida"]],
            "expected_list": [],
            "expected_msg": "Screened out 2 email addresses from blocked users",
        },
        {
            "params": [[], ["john"]],
            "expected_list": [],
            "expected_msg": "Screened out 0 email addresses from blocked users",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        emails, blocked = case["params"]
        expected_list = case["expected_list"]
        expected_msg = case["expected_msg"]
        try:
            result_list, result_msg = filter_emails(emails, blocked)
            assert result_list == expected_list, f"Expected list {expected_list}, got {result_list}"
            assert result_msg == expected_msg, f"Expected msg '{expected_msg}', got '{result_msg}'"
            log(f"SUCCESS: filter_emails({emails}, {blocked}) returned correct list and message")
            passed += 1
        except (AssertionError, TypeError, ValueError) as e:
            log(f"ERROR: filter_emails({emails}, {blocked}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: filter_emails({emails}, {blocked}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def write_log_file():
    """Write all test output to P3_test_log.md"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "P3_test_log.md")

    with open(log_path, "w") as f:
        f.write("\n".join(log_output))

    print(f"\n{'=' * 40}")
    print(f"Results saved to: P3_test_log.md")


def main():
    """Run tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log(f"# Test Results - Problem 3: Email blocked user filter")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    passed, failed = test_filter_emails()

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = passed + failed
    log(f"Total: {passed} passed, {failed} failed (out of {total_tests} tests)")

    if failed == 0:
        log("\nExcellent work! All tests passed!")
    else:
        log(f"\n{failed} test(s) need attention. Review the errors above and update your P3_solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
