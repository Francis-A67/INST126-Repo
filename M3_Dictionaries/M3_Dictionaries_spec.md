# Programming Component Exercise Module 3: Dictionaries

## Overview

In this assignment, you will practice creating, accessing, modifying, and querying dictionaries — including **nested dictionaries** and **counter/list-accumulator patterns** that you'll use in Project 3. Dictionaries are collections that map **keys** to **values**, and they are one of the most useful data structures in Python for organizing related pieces of information.

**Files in this folder:**
- `M3_Dictionaries_spec.md` - This file (instructions)
- `M3_Dictionaries_solution.py` - Your solution code (edit this file)
- `M3_Dictionaries_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M3_Dictionaries_solution.py` to fill in the stub functions
3. **Save** `M3_Dictionaries_solution.py`, then run `python M3_Dictionaries_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Common gotchas:**
- **No output from `solution.py`?** That's expected — it only *defines* your functions, it doesn't call them. To test your functions, save `solution.py` and then run `tests.py`, which imports and calls your functions. If you want to experiment interactively, use `scratchpad.py`.
- **Don't rename files or functions.** Do not change the filename for `solution.py` or the function names in it — the tests rely on these exact names to work correctly.
- **Dictionary key comparisons are exact.** `"apple"` and `"Apple"` are different keys. Match the test inputs exactly.
- **Match exact message strings** for questions that ask for an error message — the tests compare strings character-by-character.

---

## Q1: Create a dictionary from a key and value

Fill in the function body of `create_dictionary` that takes a key `k` and a value `v`, and returns a dictionary with a single entry mapping `k` to `v`.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def create_dictionary(k, v):
```

**Example test inputs and correct outputs:**
```python
create_dictionary('a', 4)       # should return {'a': 4}
create_dictionary('apples', 10) # should return {'apples': 10}
```

See more test cases in `M3_Dictionaries_tests.py` under `test_create_dictionary`.

---

## Q2: Check if a key is in a dictionary

Fill in the function body of `find_key` that takes a dictionary `d` and a `key`, and returns `True` if the key is in the dictionary and `False` otherwise.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def find_key(d, key):
```

**Example test inputs and correct outputs:**
```python
meal = {'grain': 'Pasta', 'protein': 'Chicken'}
find_key(meal, 'grain')  # should return True
find_key(meal, 'dairy')  # should return False
```

See more test cases in `M3_Dictionaries_tests.py` under `test_find_key`.

---

## Q3: Look up a value by its key (with graceful handling of missing keys)

Fill in the function body of `find_key_and_value` that takes a dictionary `d` and a `key`. The function has two paths:

- **If `key` IS in `d`:** return a message using this **exact** template: `"The value {value} corresponds to the key {key}"`. You'll probably find f-strings useful here.
- **If `key` is NOT in `d`:** return this **exact** error message string: `"Key {key} not found in dictionary"`.

This is a common defensive pattern — you check before you read to avoid crashing on a missing key. (You practiced the check itself in Q2!)

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def find_key_and_value(d, key):
```

**Example test inputs and correct outputs:**
```python
laptop = {
    'laptop_brand': 'Apple',
    'laptop_model': 'MacBook Air',
    'laptop_os': 'macOS'
}
find_key_and_value(laptop, 'laptop_model')
# should return "The value MacBook Air corresponds to the key laptop_model"

find_key_and_value(laptop, 'laptop_color')
# should return "Key laptop_color not found in dictionary"
```

*Hint: use the `in` operator to check for membership before looking up the value.*

See more test cases in `M3_Dictionaries_tests.py` under `test_find_key_and_value`.

---

## Q4: Add a new key-value pair to a dictionary

Fill in the function body of `add_to_dict` that takes a dictionary `d`, a `key`, and a `value`, and returns the dictionary with the new key-value pair added.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def add_to_dict(d, key, value):
```

**Example test inputs and correct outputs:**
```python
laptop = {'laptop_brand': 'Apple', 'laptop_model': 'MacBook Air'}
add_to_dict(laptop, 'laptop_os', 'macOS')
# should return {'laptop_brand': 'Apple', 'laptop_model': 'MacBook Air', 'laptop_os': 'macOS'}
```

See more test cases in `M3_Dictionaries_tests.py` under `test_add_to_dict`.

---

## Q5: Create a nested dictionary

Fill in the function body of `create_nested_dictionary` that takes an `id`, two keys `k1` and `k2`, and two values `v1` and `v2`, and returns a **nested dictionary** of the form `{id: {k1: v1, k2: v2}}` — one outer key (the id) mapping to an inner dictionary with two key-value pairs.

Nested dictionaries are dictionaries where the *values* are themselves dictionaries. They're useful when each "thing" you're tracking has multiple attributes (e.g., each NBA team has a wins count AND a losses count).

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def create_nested_dictionary(id, k1, v1, k2, v2):
```

**Example test inputs and correct outputs:**
```python
create_nested_dictionary("DEN", "wins", 28, "losses", 2)
# should return {"DEN": {"wins": 28, "losses": 2}}

create_nested_dictionary("INST126", "name", "Joel", "size", 100)
# should return {"INST126": {"name": "Joel", "size": 100}}
```

See more test cases in `M3_Dictionaries_tests.py` under `test_create_nested_dictionary`.

---

## Q6: Look up a value in a nested dictionary (with graceful handling of missing keys)

Fill in the function body of `find_nested_value` that takes a nested dictionary `d`, a top-level key `option`, and an `inner_key`, and retrieves the value at `d[option][inner_key]` — but with graceful error handling at **both** levels:

- **If `option` is NOT in `d`:** return this **exact** error message string: `"Key {option} not found in dictionary"`.
- **If `option` IS in `d` but `inner_key` is NOT in `d[option]`:** return this **exact** error message string: `"Key {inner_key} not found in {option}"`.
- **If both keys exist:** return the value at `d[option][inner_key]`.

This extends the defensive pattern from Q3 to two levels — you need to check the outer key first, then the inner key.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def find_nested_value(d, option, inner_key):
```

**Example test inputs and correct outputs:**
```python
teams = {
    "DEN": {"wins": 28, "losses": 2},
    "MIN": {"wins": 15, "losses": 16}
}
find_nested_value(teams, "DEN", "wins")
# should return 28

find_nested_value(teams, "DEN", "ties")
# should return "Key ties not found in DEN"

find_nested_value(teams, "PHX", "wins")
# should return "Key PHX not found in dictionary"
```

See more test cases in `M3_Dictionaries_tests.py` under `test_find_nested_value`.

---

## Q7: Update a value in a nested dictionary (with graceful handling of missing keys)

Fill in the function body of `update_nested_value` that takes a nested dictionary `d`, a top-level key `option`, an `inner_key`, and a `value`, and updates the inner dictionary at `d[option][inner_key]` to `value`:

- **If `option` is NOT in `d`:** return this **exact** error message string: `"Key {option} not found in dictionary"`.
- **If `option` IS in `d`:** set `d[option][inner_key] = value` and return the updated dictionary. (Note: if `inner_key` doesn't exist yet in the inner dict, this just creates it — that's fine!)

This extends the write pattern from Q4 to nested dictionaries, and mirrors the defensive read pattern from Q6.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def update_nested_value(d, option, inner_key, value):
```

**Example test inputs and correct outputs:**
```python
teams = {
    "DEN": {"wins": 28, "losses": 2},
    "MIN": {"wins": 15, "losses": 16}
}
update_nested_value(teams, "DEN", "wins", 29)
# should return {"DEN": {"wins": 29, "losses": 2}, "MIN": {"wins": 15, "losses": 16}}

update_nested_value(teams, "DEN", "ties", 0)
# should return {"DEN": {"wins": 28, "losses": 2, "ties": 0}, "MIN": {"wins": 15, "losses": 16}}

update_nested_value(teams, "PHX", "wins", 5)
# should return "Key PHX not found in dictionary"
```

See more test cases in `M3_Dictionaries_tests.py` under `test_update_nested_value`.

---

## Q8: Update a counter dictionary

Fill in the function body of `update_dict_count` that takes a dictionary `d` (which maps keys to integer counts) and a `key`, and returns the dictionary with the count for `key` updated:

- **If `key` is NOT in `d`:** add it with a count of `1`.
- **If `key` IS in `d`:** increment its count by `1`.

This is the **counter pattern** — a foundational dictionary use case you'll need in Project 3 (e.g., counting how many wins each NBA team has, or how many checkouts each library book has).

**Full logic credit requires using `dict.get(key, default)`** — see the hint below. A naive `if key in d: ... else: ...` solution will pass the tests but earn partial credit.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def update_dict_count(d, key):
```

**Example test inputs and correct outputs:**
```python
update_dict_count({}, 'apple')                    # should return {'apple': 1}
update_dict_count({'apple': 1}, 'apple')          # should return {'apple': 2}
update_dict_count({'apple': 5, 'banana': 3}, 'banana')
# should return {'apple': 5, 'banana': 4}
update_dict_count({'apple': 5}, 'orange')         # should return {'apple': 5, 'orange': 1}
```

*Hint: `dict.get(key, default)` returns the value at `key` if it exists, or `default` if it doesn't. So `d.get('apple', 0)` returns the count for `'apple'` if it's in `d`, or `0` if not. You can use this to write the whole update in one line:*

See more test cases in `M3_Dictionaries_tests.py` under `test_update_dict_count`.

---

## BONUS Q9 (0.25 pts): Update a dictionary of lists

Fill in the function body of `update_dict_list` that takes a dictionary `d` (which maps keys to lists), a `key`, and a `value`, and returns the dictionary with `value` appended to the list at `key`:

- **If `key` is NOT in `d`:** add it with a new list containing just `[value]`.
- **If `key` IS in `d`:** append `value` to the existing list at `d[key]`.

This is the **list-accumulator pattern** — another foundational dictionary use case (e.g., grouping all donations by team, or all posts by user).

**Full logic credit requires using `dict.get(key, default)`** with an empty list as the default. A naive `if key in d: ... else: ...` solution will pass the tests but earn partial credit.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def update_dict_list(d, key, value):
```

**Example test inputs and correct outputs:**
```python
update_dict_list({}, 'team_DEN', 100)
# should return {'team_DEN': [100]}

update_dict_list({'team_DEN': [50]}, 'team_DEN', 100)
# should return {'team_DEN': [50, 100]}

update_dict_list({'team_DEN': [50, 75]}, 'team_MIN', 25)
# should return {'team_DEN': [50, 75], 'team_MIN': [25]}
```

*Hint: just like with `update_dict_count`, `.get()` lets you handle both cases in one line:*

See more test cases in `M3_Dictionaries_tests.py` under `test_update_dict_list`.

*Hint for Q9: Note that `d.get(key, []) + [value]` creates a brand new list each time. This avoids a common bug where using `.append()` on a default mutable argument can cause unexpected sharing between keys.*

---

## BONUS Q10 (0.25 pts): Build a dictionary from two parallel lists

Fill in the function body of `dict_from_lists` that takes two lists of equal length — `keys_list` and `values_list` — and returns a dictionary where each key maps to the value at the same position in the other list.

You may assume both lists are the same length.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def dict_from_lists(keys_list, values_list):
```

**Example test inputs and correct outputs:**
```python
dict_from_lists(['a', 'b'], [4, 6])
# should return {'a': 4, 'b': 6}
```

See more test cases in `M3_Dictionaries_tests.py` under `test_dict_from_lists`.

---

## BONUS Q11 (0.25 pts): Parse a list of strings into a dictionary

Fill in the function body of `list_to_dict` that takes a list of strings (`input_list`) and a `separator` string, and returns a dictionary where each string in the list is split by the separator into a key-value pair.

You may assume each string in the input list contains exactly one separator.

**Function to modify in `M3_Dictionaries_solution.py`:**
```python
def list_to_dict(input_list, separator):
```

**Example test inputs and correct outputs:**
```python
list_to_dict(['lunch,bread', 'dinner,spaghetti'], ',')
# should return {'lunch': 'bread', 'dinner': 'spaghetti'}

list_to_dict(['bread-$2.50', 'cereal-$1.25'], '-')
# should return {'bread': '$2.50', 'cereal': '$1.25'}
```

See more test cases in `M3_Dictionaries_tests.py` under `test_list_to_dict`.
