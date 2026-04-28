"""
INST126 PCE Module 3: Dictionaries - Tests
============================================
Run this file to test your solutions: python M3_Dictionaries_tests.py
Results will be printed to the console and saved to test_log.md
"""

import os
from datetime import datetime
from M3_Dictionaries_solution import (
    create_dictionary,
    find_key_and_value,
    add_to_dict,
    create_nested_dictionary,
    find_nested_value,
    find_key,
    update_nested_value,
    update_dict_count,
    update_dict_list,
    dict_from_lists,
    list_to_dict,
)

# Global list to collect all output for the log file
log_output = []

def log(message):
    """Print message and add to log output."""
    print(message)
    log_output.append(message)


def test_create_dictionary():
    """Test Q1: Create a dictionary from a key and value"""
    log("\n## Q1: create_dictionary")
    log("-" * 40)

    cases = [
        {"params": ('a', 'b'), "expected": {'a': 'b'}},
        {"params": (0, 'b'), "expected": {0: 'b'}},
        {"params": (0, 6), "expected": {0: 6}},
        {"params": ('apples', 10), "expected": {'apples': 10}},
    ]

    passed = 0
    failed = 0

    for case in cases:
        k, v = case["params"]
        expected = case["expected"]
        try:
            result = create_dictionary(k, v)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: create_dictionary({k!r}, {v!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: create_dictionary({k!r}, {v!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: create_dictionary({k!r}, {v!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_find_key_and_value():
    """Test Q3: Look up a value by its key (with graceful handling)"""
    log("\n## Q3: find_key_and_value")
    log("-" * 40)

    cases = [
        # Happy path: key exists
        {
            "params": ({'smartphone_brand': 'Samsung', 'smartphone_model': 'S20'}, "smartphone_brand"),
            "expected": "The value Samsung corresponds to the key smartphone_brand",
        },
        {
            "params": ({'a': 'b', 'c': 'd'}, "a"),
            "expected": "The value b corresponds to the key a",
        },
        {
            "params": ({'p': 'q', 'r': 's'}, "r"),
            "expected": "The value s corresponds to the key r",
        },
        # Graceful failure: key missing
        {
            "params": ({'smartphone_brand': 'Samsung'}, "smartphone_color"),
            "expected": "Key smartphone_color not found in dictionary",
        },
        {
            "params": ({}, "anything"),
            "expected": "Key anything not found in dictionary",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, key = case["params"]
        expected = case["expected"]
        try:
            result = find_key_and_value(d, key)
            assert result == expected, f"Expected '{expected}', got '{result}'"
            log(f"SUCCESS: find_key_and_value({d}, {key!r}) returned '{result}'")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: find_key_and_value({d}, {key!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: find_key_and_value({d}, {key!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_add_to_dict():
    """Test Q4: Add a new key-value pair to a dictionary"""
    log("\n## Q4: add_to_dict")
    log("-" * 40)

    cases = [
        {
            "params": ({'l': 'm', 'n': 'o'}, 'p', 'q'),
            "expected": {'l': 'm', 'n': 'o', 'p': 'q'},
        },
        {
            "params": ({'a': 'b', 'c': 'd'}, 'p', 'q'),
            "expected": {'a': 'b', 'c': 'd', 'p': 'q'},
        },
        {
            "params": ({9: 'b', 'c': 'd'}, 66, 'q'),
            "expected": {9: 'b', 'c': 'd', 66: 'q'},
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, key, value = case["params"]
        expected = case["expected"]
        try:
            result = add_to_dict(d, key, value)
            assert result == expected, f"Expected {expected!r}, got {result!r}"
            log(f"SUCCESS: add_to_dict({d}, {key!r}, {value!r}) returned {result!r}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: add_to_dict({d}, {key!r}, {value!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: add_to_dict({d}, {key!r}, {value!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_create_nested_dictionary():
    """Test Q5: Create a nested dictionary"""
    log("\n## Q5: create_nested_dictionary")
    log("-" * 40)

    cases = [
        {
            "params": ("DEN", "wins", 28, "losses", 2),
            "expected": {"DEN": {"wins": 28, "losses": 2}},
        },
        {
            "params": ("INST126", "name", "Joel", "size", 100),
            "expected": {"INST126": {"name": "Joel", "size": 100}},
        },
        {
            "params": (1, "a", "b", "c", "d"),
            "expected": {1: {"a": "b", "c": "d"}},
        },
        {
            "params": ("MIN", "wins", 15, "losses", 16),
            "expected": {"MIN": {"wins": 15, "losses": 16}},
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        id, k1, v1, k2, v2 = case["params"]
        expected = case["expected"]
        try:
            result = create_nested_dictionary(id, k1, v1, k2, v2)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: create_nested_dictionary({id!r}, {k1!r}, {v1!r}, {k2!r}, {v2!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: create_nested_dictionary({id!r}, {k1!r}, {v1!r}, {k2!r}, {v2!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: create_nested_dictionary({id!r}, {k1!r}, {v1!r}, {k2!r}, {v2!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_find_nested_value():
    """Test Q6: Look up a value in a nested dictionary (with graceful handling)"""
    log("\n## Q6: find_nested_value")
    log("-" * 40)

    teams = {
        "DEN": {"wins": 28, "losses": 2},
        "MIN": {"wins": 15, "losses": 16},
        "OKC": {"wins": 30, "losses": 1},
    }

    cases = [
        # Happy path: both keys exist
        {
            "params": (teams, "DEN", "wins"),
            "expected": 28,
        },
        {
            "params": (teams, "DEN", "losses"),
            "expected": 2,
        },
        {
            "params": (teams, "MIN", "wins"),
            "expected": 15,
        },
        {
            "params": (teams, "OKC", "losses"),
            "expected": 1,
        },
        # Graceful failure: outer key missing
        {
            "params": (teams, "PHX", "wins"),
            "expected": "Key PHX not found in dictionary",
        },
        {
            "params": ({}, "anything", "wins"),
            "expected": "Key anything not found in dictionary",
        },
        # Graceful failure: outer key exists, inner key missing
        {
            "params": (teams, "DEN", "ties"),
            "expected": "Key ties not found in DEN",
        },
        {
            "params": (teams, "MIN", "win_pct"),
            "expected": "Key win_pct not found in MIN",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, option, inner_key = case["params"]
        expected = case["expected"]
        try:
            result = find_nested_value(d, option, inner_key)
            assert result == expected, f"Expected {expected!r}, got {result!r}"
            log(f"SUCCESS: find_nested_value(..., {option!r}, {inner_key!r}) returned {result!r}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: find_nested_value(..., {option!r}, {inner_key!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: find_nested_value(..., {option!r}, {inner_key!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_find_key():
    """Test Q2: Check if a key is in a dictionary"""
    log("\n## Q2: find_key")
    log("-" * 40)

    cases = [
        {"params": ({'smartphone_brand': 'Apple'}, 'smartphone_brand'), "expected": True},
        {"params": ({'smartphone_brand': 'Apple'}, 'no'), "expected": False},
        {"params": ({'a': 'b', 0: 'd'}, 0), "expected": True},
        {"params": ({}, 'anything'), "expected": False},
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, key = case["params"]
        expected = case["expected"]
        try:
            result = find_key(d, key)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: find_key({d}, {key!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: find_key({d}, {key!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: find_key({d}, {key!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_update_nested_value():
    """Test Q7: Update a value in a nested dictionary (with graceful handling)"""
    log("\n## Q7: update_nested_value")
    log("-" * 40)

    cases = [
        # Happy path: update existing inner key
        {
            "params": ({"DEN": {"wins": 28, "losses": 2}, "MIN": {"wins": 15, "losses": 16}}, "DEN", "wins", 29),
            "expected": {"DEN": {"wins": 29, "losses": 2}, "MIN": {"wins": 15, "losses": 16}},
        },
        {
            "params": ({"DEN": {"wins": 28, "losses": 2}}, "DEN", "losses", 3),
            "expected": {"DEN": {"wins": 28, "losses": 3}},
        },
        # Happy path: add new inner key (creates it)
        {
            "params": ({"DEN": {"wins": 28, "losses": 2}}, "DEN", "ties", 0),
            "expected": {"DEN": {"wins": 28, "losses": 2, "ties": 0}},
        },
        # Graceful failure: outer key missing
        {
            "params": ({"DEN": {"wins": 28}}, "PHX", "wins", 5),
            "expected": "Key PHX not found in dictionary",
        },
        {
            "params": ({}, "anything", "key", 1),
            "expected": "Key anything not found in dictionary",
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, option, inner_key, value = case["params"]
        expected = case["expected"]
        try:
            result = update_nested_value(d, option, inner_key, value)
            assert result == expected, f"Expected {expected!r}, got {result!r}"
            log(f"SUCCESS: update_nested_value(..., {option!r}, {inner_key!r}, {value!r}) returned {result!r}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: update_nested_value(..., {option!r}, {inner_key!r}, {value!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: update_nested_value(..., {option!r}, {inner_key!r}, {value!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_update_dict_count():
    """Test Q8: Update a counter dictionary"""
    log("\n## Q8: update_dict_count")
    log("-" * 40)

    cases = [
        # Key not in dict: initialize to 1
        {"params": ({}, 'apple'), "expected": {'apple': 1}},
        {"params": ({'apple': 5}, 'orange'), "expected": {'apple': 5, 'orange': 1}},
        {"params": ({'DEN': 28, 'MIN': 15}, 'PHX'), "expected": {'DEN': 28, 'MIN': 15, 'PHX': 1}},
        # Key in dict: increment
        {"params": ({'apple': 1}, 'apple'), "expected": {'apple': 2}},
        {"params": ({'apple': 5, 'banana': 3}, 'banana'), "expected": {'apple': 5, 'banana': 4}},
        {"params": ({'DEN': 28}, 'DEN'), "expected": {'DEN': 29}},
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, key = case["params"]
        expected = case["expected"]
        try:
            result = update_dict_count(d, key)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: update_dict_count({d}, {key!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: update_dict_count({d}, {key!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: update_dict_count({d}, {key!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_update_dict_list():
    """Test BONUS Q9: Update a dictionary of lists"""
    log("\n## BONUS Q9: update_dict_list")
    log("-" * 40)

    cases = [
        # Key not in dict: create new list with [value]
        {"params": ({}, 'team_DEN', 100), "expected": {'team_DEN': [100]}},
        {"params": ({'team_DEN': [50]}, 'team_MIN', 25), "expected": {'team_DEN': [50], 'team_MIN': [25]}},
        # Key in dict: append value
        {"params": ({'team_DEN': [50]}, 'team_DEN', 100), "expected": {'team_DEN': [50, 100]}},
        {"params": ({'team_DEN': [50, 75]}, 'team_DEN', 100), "expected": {'team_DEN': [50, 75, 100]}},
        # Mixed
        {"params": ({'a': [1, 2]}, 'a', 3), "expected": {'a': [1, 2, 3]}},
        {"params": ({'a': [1]}, 'b', 'hello'), "expected": {'a': [1], 'b': ['hello']}},
    ]

    passed = 0
    failed = 0

    for case in cases:
        d, key, value = case["params"]
        expected = case["expected"]
        try:
            result = update_dict_list(d, key, value)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: update_dict_list({d}, {key!r}, {value!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: update_dict_list({d}, {key!r}, {value!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: update_dict_list({d}, {key!r}, {value!r}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_dict_from_lists():
    """Test BONUS Q10: Build a dictionary from two parallel lists"""
    log("\n## BONUS Q10: dict_from_lists")
    log("-" * 40)

    cases = [
        {"params": (['a', 'b'], ['c', 'd']), "expected": {'a': 'c', 'b': 'd'}},
        {"params": ([0, 'b'], ['c', 1]), "expected": {0: 'c', 'b': 1}},
        {"params": ([0, 6, 8, 10], [5, 1, 2, 3]), "expected": {0: 5, 6: 1, 8: 2, 10: 3}},
    ]

    passed = 0
    failed = 0

    for case in cases:
        keys, values = case["params"]
        expected = case["expected"]
        try:
            result = dict_from_lists(keys, values)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: dict_from_lists({keys}, {values}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: dict_from_lists({keys}, {values}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: dict_from_lists({keys}, {values}) raised exception: {e}")
            failed += 1

    if failed == 0:
        log(f"\nCongrats! All {passed} test cases passed!")
    else:
        log(f"\n{passed} passed, {failed} failed.")
        log("(If you see 'got None', the function may not be returning a value yet.)")

    return passed, failed


def test_list_to_dict():
    """Test BONUS Q11: Parse a list of strings into a dictionary"""
    log("\n## BONUS Q11: list_to_dict")
    log("-" * 40)

    cases = [
        {
            "params": (["lunch,bread", "breakfast,cereal", "dinner,spaghetti"], ","),
            "expected": {"lunch": "bread", "breakfast": "cereal", "dinner": "spaghetti"},
        },
        {
            "params": (["bread-$2.50", "cereal-$1.25", "spaghetti-$5.00"], "-"),
            "expected": {"bread": "$2.50", "cereal": "$1.25", "spaghetti": "$5.00"},
        },
        {
            "params": (["INST126,undergraduate", "INST326,undergraduate", "INST802,graduate"], ","),
            "expected": {"INST126": "undergraduate", "INST326": "undergraduate", "INST802": "graduate"},
        },
    ]

    passed = 0
    failed = 0

    for case in cases:
        input_list, separator = case["params"]
        expected = case["expected"]
        try:
            result = list_to_dict(input_list, separator)
            assert result == expected, f"Expected {expected}, got {result}"
            log(f"SUCCESS: list_to_dict({input_list}, {separator!r}) returned {result}")
            passed += 1
        except AssertionError as e:
            log(f"ERROR: list_to_dict({input_list}, {separator!r}) - {e}")
            failed += 1
        except Exception as e:
            log(f"ERROR: list_to_dict({input_list}, {separator!r}) raised exception: {e}")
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
    log(f"# Test Results - M3_Dictionaries")
    log(f"Run at: {timestamp}")
    log("=" * 40)

    total_passed = 0
    total_failed = 0

    tests = [
        test_create_dictionary,
        test_find_key,
        test_find_key_and_value,
        test_add_to_dict,
        test_create_nested_dictionary,
        test_find_nested_value,
        test_update_nested_value,
        test_update_dict_count,
        test_update_dict_list,
        test_dict_from_lists,
        test_list_to_dict,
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
