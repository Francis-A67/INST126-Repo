"""
Project 2 - Problem 4: Rock paper scissors - Tests
====================================================
Run this file to test your solution: python P4_tests.py
Results will be printed to the console and saved to P4_test_log.md
"""

import os
from datetime import datetime
from P4_solution import rock_paper_scissors

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_rock_paper_scissors():
    """Test Problem 4: Rock paper scissors"""
    log("\n## Problem 4: rock_paper_scissors")
    log("-" * 40)

    cases = [
        {
            "params": [["R", "P", "S"], ["P", "S", "R"]],
            "expected": "Player 2 wins, with 3 wins to 0 wins for Player 1",
        },
        {
            "params": [["R", "R", "R"], ["S", "P", "S"]],
            "expected": "Player 1 wins, with 2 wins to 1 wins for Player 2",
        },
        {
            "params": [["P", "P", "S"], ["R", "R", "P"]],
            "expected": "Player 1 wins, with 3 wins to 0 wins for Player 2",
        },
        {
            "params": [["S", "S", "P"], ["R", "P", "R"]],
            "expected": "Player 1 wins, with 2 wins to 1 wins for Player 2",
        },
        {
            "params": [["R", "S", "S"], ["P", "S", "R"]],
            "expected": "Player 2 wins, with 2 wins to 0 wins for Player 1",
        },
        {
            "params": [["S", "P", "R"], ["S", "P", "R"]],
            "expected": "Draw! Each player has 0 apiece",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        p1, p2 = case["params"]
        expected = case["expected"]
        try:
            result = rock_paper_scissors(p1, p2)
            assert result == expected, f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: rock_paper_scissors({p1}, {p2}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: rock_paper_scissors({p1}, {p2}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: rock_paper_scissors({p1}, {p2}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def write_log_file():
    """Write all test output to P4_test_log.md"""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    log_path = os.path.join(script_dir, "P4_test_log.md")

    with open(log_path, "w") as f:
        f.write("\n".join(log_output))

    print(f"\n{'=' * 40}")
    print(f"Results saved to: P4_test_log.md")


def main():
    """Run tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log(f"# Test Results - Problem 4: Rock paper scissors")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    passed, failed = test_rock_paper_scissors()

    # Summary
    log("\n" + "=" * 40)
    log("## SUMMARY")
    total_tests = passed + failed
    log(f"Total: {passed} passed, {failed} failed (out of {total_tests} tests)")

    if failed == 0:
        log("\nExcellent work! All tests passed!")
    else:
        log(f"\n{failed} test(s) need attention. Review the errors above and update your P4_solution.py file.")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
