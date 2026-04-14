"""
Project 2 - Problem 2: Sensitive word redacter - Tests
=======================================================
Run this file to test your solution: python P2_tests.py
Results will be printed to the console and saved to P2_test_log.md

NOTE: Tests that compare lists check both the content AND the order of elements.
For example, [1, 2, 3] and [3, 2, 1] are NOT considered equal.
Make sure your function returns elements in the expected order.
"""

import os
from datetime import datetime
from P2_solution import sensitive_word_redacter

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_sensitive_word_redacter():
    """Test Problem 2: Sensitive word redacter"""
    log("\n## Problem 2: sensitive_word_redacter")
    log("-" * 40)

    cases = [
        {
            "params": [['she', 'sells', 'sea-shells', 'on', 'the', 'sea-shore', 'she', 'sells'], ['she', 'sea-shells']],
            "expected_list": ['REDACTED', 'sells', 'REDACTED', 'on', 'the', 'sea-shore', 'REDACTED', 'sells'],
            "expected_msg": "Redacted 3 instances of sensitive words",
        },
        {
            "params": [['hello', 'world', 'this', 'is', 'a', 'test'], ['foo', 'bar']],
            "expected_list": ['hello', 'world', 'this', 'is', 'a', 'test'],
            "expected_msg": "Redacted 0 instances of sensitive words",
        },
        {
            "params": [['she', 'sells', 'sea-shells'], ['she', 'sells', 'sea-shells']],
            "expected_list": ['REDACTED', 'REDACTED', 'REDACTED'],
            "expected_msg": "Redacted 3 instances of sensitive words",
        },
        {
            "params": [['she', 'sells', 'seashells', 'seashells'], ['seashells', 'sells']],
            "expected_list": ['she', 'REDACTED', 'REDACTED', 'REDACTED'],
            "expected_msg": "Redacted 3 instances of sensitive words",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        words, sensitive_words = case["params"]
        expected_list = case["expected_list"]
        expected_msg = case["expected_msg"]
        try:
            result_list, result_msg = sensitive_word_redacter(words, sensitive_words)
            assert result_list == expected_list, f"Expected list {expected_list}, got {result_list}"
            assert result_msg == expected_msg, f"Expected msg '{expected_msg}', got '{result_msg}'"
            log(f"SUCCESS: sensitive_word_redacter({words}, {sensitive_words}) returned correct list and message")
            passed += 1
        except (AssertionError, TypeError, ValueError) as e:
            log(f"ERROR: sensitive_word_redacter({words}, {sensitive_words}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: sensitive_word_redacter({words}, {sensitive_words}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def write_log_file():
    """Write all test output to P2_test_log.md"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "P2_test_log.md")

    with open(log_path, "w") as f:
        f.write("\n".join(log_output))

    print(f"\n{'=' * 40}")
    print(f"Results saved to: P2_test_log.md")


def main():
    """Run tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log(f"# Test Results - Problem 2: Sensitive word redacter")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    passed, failed = test_sensitive_word_redacter()

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = passed + failed
    log(f"Total: {passed} passed, {failed} failed (out of {total_tests} tests)")

    if failed == 0:
        log("\nExcellent work! All tests passed!")
    else:
        log(f"\n{failed} test(s) need attention. Review the errors above and update your P2_solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
