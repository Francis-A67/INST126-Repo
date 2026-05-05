"""
INST126 PCE Module 3: Files - Tests
=====================================
Run this file to test your solutions: python M3_Files_tests.py
Results will be printed to the console and saved to test_log.md
"""

import os

# Ensure working directory is this script's folder (so data files are found)
os.chdir(os.path.dirname(os.path.abspath(__file__)))
from datetime import datetime
from M3_Files_solution import (
    read_text_file,
    read_subdirect,
    file_to_list,
    filter_lines,
    create_new_file,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_read_text_file():
    """Test Q1: Read the contents of a file"""
    log("\n## Q1: read_text_file")
    log("-" * 40)

    cases = [
        {"params": "myfile.txt", "expected": "In INST126, we learn problem formulation and Python."},
        {"params": "myfile2.txt", "expected": "Hello World"},
        {"params": "myfile3.txt", "expected": "Test 3"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        filename = case["params"]
        expected = case["expected"]
        try:
            result = read_text_file(filename)
            # Strip trailing whitespace/newlines for comparison
            if result is not None:
                result = result.strip()
            assert result == expected, f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: read_text_file({filename!r}) returned '{result}'")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: read_text_file({filename!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: read_text_file({filename!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_read_subdirect():
    """Test Q2: Read a file from a subdirectory"""
    log("\n## Q2: read_subdirect")
    log("-" * 40)

    cases = [
        {"params": ('subfile.txt', 'Subfile'), "expected": "You accessed the subfile!"},
        {"params": ('myfile4.txt', 'Subfile'), "expected": "you made it!"},
        {"params": ('myfile5.txt', 'Subfile'), "expected": "INST126 is the best class"},
        {"params": ('myfile6.txt', 'Subfile2'), "expected": "Hello again"},
    ]

    passed = 0
    failed = 0

    for case in cases:
        filename, subdir = case["params"]
        expected = case["expected"]
        try:
            result = read_subdirect(filename, subdir)
            if result is not None:
                result = result.strip()
            assert result == expected, f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: read_subdirect({filename!r}, {subdir!r}) returned '{result}'")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: read_subdirect({filename!r}, {subdir!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: read_subdirect({filename!r}, {subdir!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_file_to_list():
    """Test Q3: Read a file into a list of lines"""
    log("\n## Q3: file_to_list")
    log("-" * 40)

    cases = [
        {"params": "listfile.txt", "expected": ['a\n', 'b\n', 'c\n', 'd\n', 'e\n', 'f\n', 'g']},
        {"params": "listfile2.txt", "expected": ["apple\n", "banana\n", "orange\n", "kiwi\n", "pineapple"]},
        {"params": "listfile3.txt", "expected": ["INST123\n", "INST126\n", "INST201\n", "INST326"]},
    ]

    passed = 0
    failed = 0

    for case in cases:
        filename = case["params"]
        expected = case["expected"]
        try:
            result = file_to_list(filename)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: file_to_list({filename!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: file_to_list({filename!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: file_to_list({filename!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_filter_lines():
    """Test Q4: Filter lines of a file by keyword"""
    log("\n## Q4: filter_lines")
    log("-" * 40)

    cases = [
        {"params": ("filtertest1.txt", "name"), "expected": ['hello my name is sarah', 'what is your name?']},
        {"params": ("filtertest2.txt", "muffins"), "expected": ['i really like to eat blueberry muffins', 'but also chocolate muffins']},
        {"params": ("filtertest1.txt", "programming"), "expected": ['i like programming']},
        {"params": ("filtertest2.txt", "chocolate"), "expected": ['and chocolate chip cookies', 'but also chocolate muffins']},
    ]

    passed = 0
    failed = 0

    for case in cases:
        filename, keyword = case["params"]
        expected = case["expected"]
        try:
            result = filter_lines(filename, keyword)
            # Strip whitespace from each line for comparison
            if result is not None:
                result_clean = [s.strip() for s in result]
            else:
                result_clean = None
            assert result_clean == expected, f"Expected {expected}, got {result_clean}"
            log(f"SUCCESS: filter_lines({filename!r}, {keyword!r}) returned {result_clean}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: filter_lines({filename!r}, {keyword!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: filter_lines({filename!r}, {keyword!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_create_new_file():
    """Test Q5: Write contents to a new file"""
    log("\n## Q5: create_new_file")
    log("-" * 40)

    cases = [
        {"params": ("helloworld.txt", "Hello world"), "expected": "Hello world"},
        {"params": ("class.txt", "INST 126"), "expected": "INST 126"},
        {"params": ("message.txt", "Hey there"), "expected": "Hey there"},
    ]

    passed = 0
    failed = 0

    created_files = []

    for case in cases:
        filename, content = case["params"]
        expected = case["expected"]
        try:
            # Clean up any pre-existing file from prior runs
            if os.path.exists(filename):
                os.remove(filename)

            result = create_new_file(filename, content)
            created_files.append(filename)
            # Check that function returned expected content
            if result is not None:
                result_stripped = result.strip()
            else:
                result_stripped = None
            assert result_stripped == expected, f"Function returned '{result}', expected '{expected}'"

            # Check that file was actually created with correct contents
            assert os.path.exists(filename), f"File {filename} was not created"
            with open(filename, 'r') as f:
                actual_contents = f.read().strip()
            assert actual_contents == expected, f"File contents '{actual_contents}' != expected '{expected}'"

            log(f"SUCCESS: create_new_file({filename!r}, {content!r}) created file and returned '{result_stripped}'")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: create_new_file({filename!r}, {content!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: create_new_file({filename!r}, {content!r}) raised exception: {e}")
            failed += 1

    # Clean up files that were created during the test
    for fname in created_files:
        if os.path.exists(fname):
            os.remove(fname)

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
    log(f"# Test Results - M3_Files")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    tests = [
        test_read_text_file,
        test_read_subdirect,
        test_file_to_list,
        test_filter_lines,
        test_create_new_file,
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

    write_log_file()


if __name__ == "__main__":
    main()
