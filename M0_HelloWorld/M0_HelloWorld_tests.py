"""
INST126 PCE Module 0: Hello World - Tests
=========================================
Run this file to test your solution: python M0_HelloWorld_tests.py
Results will be printed to the console and saved to test_log.md
"""

import os
from datetime import datetime
from M0_HelloWorld_solution import greeting

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_greeting():
    """Test Q1: Create a greeting"""
    log("\n## Q1: greeting")
    log("-" * 40)

    passed = 0
    failed = 0

    # Test 1: Check that name was changed from default
    try:
        result = greeting("Python", "INST126")
        if "YOUR NAME HERE" in result:
            log(f"ERROR: greeting(\"Python\") - You need to replace \"YOUR NAME HERE\" with your actual name!")
            log(f"       Got: \"{result}\"")
            failed += 1
        else:
            log(f"SUCCESS: You replaced the placeholder with your name!")
            passed += 1
    except Exception as e:
        log(f"ERROR: greeting(\"Python\") raised exception: {e}")
        failed += 1

    # Summary
    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
        # Show the student their greeting
        result = greeting("programming", "INST126")
        log(f"\nYour greeting: \"{result}\"")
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
    log("# Test Results - M0_HelloWorld")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    # Run all tests
    passed, failed = test_greeting()
    total_passed += passed
    total_failed += failed

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = total_passed + total_failed
    log(f"Total: {total_passed} passed, {total_failed} failed (out of {total_tests} tests)")

    if total_failed == 0:
        log("\nExcellent work! You're all set up and ready to go!")
    else:
        log(f"\n{total_failed} test(s) need attention. Review the errors above and update your solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
