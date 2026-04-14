"""
INST126 Project 1 - Tests
=========================
Run this file to test your solutions: python Project1_tests.py
Results will be printed to the console and saved to test_log.md

Note: You only need to complete ONE problem, so it's expected that
most tests will fail with "got None" until you implement them.
"""

import os
from datetime import datetime
from Project1_solution import (
    wedding_usher,
    diagnose,
    touchdown_call,
    hero_attack,
    rock_paper_scissors,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_wedding_usher():
    """Test Problem 1: Wedding Usher"""
    log("\n## Problem 1: wedding_usher")
    log("-" * 40)

    cases = [
        {"params": ("family", "bride"), "expected": "front"},
        {"params": ("family", "groom"), "expected": "front"},
        {"params": ("family", "both"), "expected": "front"},
        {"params": ("friend", "bride"), "expected": "left"},
        {"params": ("friend", "groom"), "expected": "right"},
        {"params": ("friend", "both"), "expected": "front"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        relationship, close_to = case["params"]
        expected = case["expected"]
        try:
            result = wedding_usher(relationship, close_to)
            assert result == expected, f"Expected \"{expected}\", got \"{result}\""
            log(f"SUCCESS: wedding_usher(\"{relationship}\", \"{close_to}\") returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: wedding_usher(\"{relationship}\", \"{close_to}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: wedding_usher(\"{relationship}\", \"{close_to}\") raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_diagnose():
    """Test Problem 2: COVID Diagnostic"""
    log("\n## Problem 2: diagnose")
    log("-" * 40)

    cases = [
        # Runny nose always returns probablyNo
        {"params": (99, False, True), "expected": "probablyNo"},
        {"params": (101, True, True), "expected": "probablyNo"},
        # Fever AND cough (no runny nose) returns probablyYes
        {"params": (101, True, False), "expected": "probablyYes"},
        # Fever only OR cough only returns possiblyYes
        {"params": (101, False, False), "expected": "possiblyYes"},
        {"params": (99, True, False), "expected": "possiblyYes"},
        # Boundary: exactly 100 is NOT a fever
        {"params": (100, True, False), "expected": "possiblyYes"},
        {"params": (100, False, False), "expected": "probablyNo"},
        # No symptoms returns probablyNo
        {"params": (99, False, False), "expected": "probablyNo"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        temp, cough, runny = case["params"]
        expected = case["expected"]
        try:
            result = diagnose(temp, cough, runny)
            assert result == expected, f"Expected \"{expected}\", got \"{result}\""
            log(f"SUCCESS: diagnose({temp}, {cough}, {runny}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: diagnose({temp}, {cough}, {runny}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: diagnose({temp}, {cough}, {runny}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_touchdown_call():
    """Test Problem 3: Football Touchdown Caller"""
    log("\n## Problem 3: touchdown_call")
    log("-" * 40)

    cases = [
        # Ball doesn't break plane - never a touchdown
        {"params": (False, "run", True, True), "expected": False},
        {"params": (False, "catch", True, True), "expected": False},
        # Run with break plane - always touchdown (feet/control don't matter)
        {"params": (True, "run", True, True), "expected": True},
        {"params": (True, "run", False, False), "expected": True},
        {"params": (True, "run", True, False), "expected": True},
        # Catch with break plane - needs both feet AND control
        {"params": (True, "catch", True, True), "expected": True},
        {"params": (True, "catch", True, False), "expected": False},
        {"params": (True, "catch", False, True), "expected": False},
        {"params": (True, "catch", False, False), "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        break_plane, manner, both_feet, in_control = case["params"]
        expected = case["expected"]
        try:
            result = touchdown_call(break_plane, manner, both_feet, in_control)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: touchdown_call({break_plane}, \"{manner}\", {both_feet}, {in_control}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: touchdown_call({break_plane}, \"{manner}\", {both_feet}, {in_control}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: touchdown_call({break_plane}, \"{manner}\", {both_feet}, {in_control}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_hero_attack():
    """Test Problem 4: Hero Attack Effect Calculator"""
    log("\n## Problem 4: hero_attack")
    log("-" * 40)

    cases = [
        # Enemy is NOT a hero
        {"params": ("special", True, False), "expected": "super_effective"},
        {"params": ("normal", True, False), "expected": "effective"},
        {"params": ("special", False, False), "expected": "effective"},
        {"params": ("normal", False, False), "expected": "somewhat_effective"},
        # Enemy IS a hero
        {"params": ("special", True, True), "expected": "effective"},
        {"params": ("special", False, True), "expected": "somewhat_effective"},
        {"params": ("normal", True, True), "expected": "ineffective"},
        {"params": ("normal", False, True), "expected": "ineffective"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        attack, magic, enemy_hero = case["params"]
        expected = case["expected"]
        try:
            result = hero_attack(attack, magic, enemy_hero)
            assert result == expected, f"Expected \"{expected}\", got \"{result}\""
            log(f"SUCCESS: hero_attack(\"{attack}\", {magic}, {enemy_hero}) returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: hero_attack(\"{attack}\", {magic}, {enemy_hero}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: hero_attack(\"{attack}\", {magic}, {enemy_hero}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_rock_paper_scissors():
    """Test Problem 5: Rock Paper Scissors Game"""
    log("\n## Problem 5: rock_paper_scissors")
    log("-" * 40)

    cases = [
        {"params": ("rock", "paper"), "expected": "Player 2 wins"},
        {"params": ("rock", "scissors"), "expected": "Player 1 wins"},
        {"params": ("rock", "rock"), "expected": "Match Draw"},
        {"params": ("paper", "rock"), "expected": "Player 1 wins"},
        {"params": ("paper", "scissors"), "expected": "Player 2 wins"},
        {"params": ("paper", "paper"), "expected": "Match Draw"},
        {"params": ("scissors", "rock"), "expected": "Player 2 wins"},
        {"params": ("scissors", "paper"), "expected": "Player 1 wins"},
        {"params": ("scissors", "scissors"), "expected": "Match Draw"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        p1, p2 = case["params"]
        expected = case["expected"]
        try:
            result = rock_paper_scissors(p1, p2)
            assert result == expected, f"Expected \"{expected}\", got \"{result}\""
            log(f"SUCCESS: rock_paper_scissors(\"{p1}\", \"{p2}\") returned \"{result}\"")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: rock_paper_scissors(\"{p1}\", \"{p2}\") - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: rock_paper_scissors(\"{p1}\", \"{p2}\") raised exception: {e}")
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
    print("Results saved to: test_log.md")


def main():
    """Run all tests and generate log file."""
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log("# Test Results - Project 1")
    log(f"Run at: {timestamp}")
    log("=" * 40)
    log("\nNote: You only need to complete ONE problem.")
    log("Other problems will show errors until you implement them.")

    total_passed = 0
    total_failed = 0

    # Run all tests
    tests = [
        test_wedding_usher,
        test_diagnose,
        test_touchdown_call,
        test_hero_attack,
        test_rock_paper_scissors,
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
    elif total_passed > 0:
        log("\nYou've made progress! Review the errors above for any problems you're working on.")
    else:
        log("\nNo functions implemented yet. Choose a problem and fill in the function in solution.py!")

    # Write log file
    write_log_file()


if __name__ == "__main__":
    main()
