"""
Project 2 - Problem 5: Data cleaner - Tests
=============================================
Run this file to test your solution: python P5_tests.py
Results will be printed to the console and saved to P5_test_log.md
"""

import os
from datetime import datetime
from P5_solution import summarize_sales_records

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_summarize_sales_records():
    """Test Problem 5: Data cleaner"""
    log("\n## Problem 5: summarize_sales_records")
    log("-" * 40)

    cases = [
        {
            "params": ["$1,000", "$5,000", "$10,000"],
            "expected": "Highest sale was $10000; Lowest sale was $1000",
        },
        {
            "params": ["$500", "$15,000", "-$200", "$2,000"],
            "expected": "Highest sale was $2000; Lowest sale was $500",
        },
        {
            "params": ["$12,000", "$10,000", "$8,000"],
            "expected": "Highest sale was $10000; Lowest sale was $8000",
        },
        {
            "params": ["$100", "$1,000", "$3,500", "$0", "$-10"],
            "expected": "Highest sale was $3500; Lowest sale was $0",
        },
        {
            "params": ["$0", "$-500", "$7,000", "$9,999"],
            "expected": "Highest sale was $9999; Lowest sale was $0",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        records = case["params"]
        expected = case["expected"]
        try:
            result = summarize_sales_records(records)
            assert result == expected, f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: summarize_sales_records({records}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: summarize_sales_records({records}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: summarize_sales_records({records}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def write_log_file():
    """Write all test output to P5_test_log.md"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "P5_test_log.md")

    with open(log_path, "w") as f:
        f.write("\n".join(log_output))

    print(f"\n{'=' * 40}")
    print(f"Results saved to: P5_test_log.md")


def main():
    """Run tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log(f"# Test Results - Problem 5: Data cleaner")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    passed, failed = test_summarize_sales_records()

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = passed + failed
    log(f"Total: {passed} passed, {failed} failed (out of {total_tests} tests)")

    if failed == 0:
        log("\nExcellent work! All tests passed!")
    else:
        log(f"\n{failed} test(s) need attention. Review the errors above and update your P5_solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
