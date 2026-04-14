"""
Project 2 - Problem 1: Word trimmer - Tests
=============================================
Run this file to test your solution: python P1_tests.py
Results will be printed to the console and saved to P1_test_log.md

NOTE: Tests that compare lists check both the content AND the order of elements.
For example, [1, 2, 3] and [3, 2, 1] are NOT considered equal.
Make sure your function returns elements in the expected order.
"""

import os
from datetime import datetime
from P1_solution import clean_words

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_clean_words():
    """Test Problem 1: Word trimmer"""
    log("\n## Problem 1: clean_words")
    log("-" * 40)

    cases = [
        {
            "params": [["apple", "banana", "cat"], 6],
            "expected_list": ["apple", "banana", "cat"],
            "expected_msg": "Truncated 0 words that were over the character limit",
        },
        {
            "params": [["apple", "banana", "elephant"], 5],
            "expected_list": ["apple", "banan...", "eleph..."],
            "expected_msg": "Truncated 2 words that were over the character limit",
        },
        {
            "params": [["supercalifragilisticexpialidocious", "hippopotamus", "dandelion"], 3],
            "expected_list": ["sup...", "hip...", "dan..."],
            "expected_msg": "Truncated 3 words that were over the character limit",
        },
        {
            "params": [["a", "bc", "def"], 10],
            "expected_list": ["a", "bc", "def"],
            "expected_msg": "Truncated 0 words that were over the character limit",
        },
        {
            "params": [[], 4],
            "expected_list": [],
            "expected_msg": "Truncated 0 words that were over the character limit",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        words, M = case["params"]
        expected_list = case["expected_list"]
        expected_msg = case["expected_msg"]
        try:
            result_list, result_msg = clean_words(words, M)
            assert result_list == expected_list, f"Expected list {expected_list}, got {result_list}"
            assert result_msg == expected_msg, f"Expected msg '{expected_msg}', got '{result_msg}'"
            log(f"SUCCESS: clean_words({words}, {M}) returned correct list and message")
            passed += 1
        except (AssertionError, TypeError, ValueError) as e:
            log(f"ERROR: clean_words({words}, {M}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: clean_words({words}, {M}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def write_log_file():
    """Write all test output to P1_test_log.md"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "P1_test_log.md")

    with open(log_path, "w") as f:
        f.write("\n".join(log_output))

    print(f"\n{'=' * 40}")
    print(f"Results saved to: P1_test_log.md")


def main():
    """Run tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log(f"# Test Results - Problem 1: Word trimmer")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    passed, failed = test_clean_words()

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = passed + failed
    log(f"Total: {passed} passed, {failed} failed (out of {total_tests} tests)")

    if failed == 0:
        log("\nExcellent work! All tests passed!")
    else:
        log(f"\n{failed} test(s) need attention. Review the errors above and update your P1_solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
