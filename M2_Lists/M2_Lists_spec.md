# Programming Component Exercise Module 2: Lists

## Overview

In this assignment, you will practice working with lists — creating them, checking their properties, computing with their contents, and accessing elements by position.

**Files in this folder:**
- `M2_Lists_spec.md` - This file (instructions)
- `M2_Lists_solution.py` - Your solution code (edit this file)
- `M2_Lists_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M2_Lists_solution.py` to fill in the stub functions
3. **Save** `M2_Lists_solution.py`, then run `python M2_Lists_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Common gotchas:**
- **No output from `solution.py`?** That's expected — it only *defines* your functions, it doesn't call them. To test your functions, save `solution.py` and then run `tests.py`, which imports and calls your functions. If you want to experiment interactively, use `scratchpad.py`.
- **Don't rename files or functions.** Do not change the filename for `solution.py` or the function names in it — the tests rely on these exact names to work correctly.
- **List order matters.** The tests compare lists using `==`, which checks both the **content** and the **order** of elements. For example, `[1, 2, 3]` and `[3, 2, 1]` are NOT considered equal. Make sure your functions return elements in the expected order.

---

## Q1: Create a list

The goal of this function is to take four items and put them into a list in order.

Fill in the function body of `create_list` that takes four parameters — `item_string` (a string), `item_int` (an int), `item_float` (a float), and `item_list` (a list) — and returns a list containing those four items in order.

**Function to modify in `M2_Lists_solution.py`:**
```python
def create_list(item_string, item_int, item_float, item_list):
```

**Example test inputs and correct outputs:**
```python
create_list("apples", 5, 2.0, [1, 2, 3])  # should return ["apples", 5, 2.0, [1, 2, 3]]
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Lists_tests.py` under the name `test_create_list`.

---

## Q2: Check if list has at least N items in it

The goal of this function is to check whether a list meets a minimum length requirement.

Fill in the function body of `min_list_len` that takes a list (`input_list`) and a minimum length (`min_length`, an int), and returns `True` if the list has at least that many items in it, and `False` otherwise.

**Function to modify in `M2_Lists_solution.py`:**
```python
def min_list_len(input_list, min_length):
```

**Example test inputs and correct outputs:**
```python
min_list_len([], 5)       # should return False
min_list_len([7, 8, 9], 2)  # should return True
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Lists_tests.py` under the name `test_min_list_len`.

---

## Q3: Get the first N items from a list

The goal of this function is to extract a sublist containing only the first N items from a list, using slicing.

Fill in the function body of `get_first_n` that takes a list (`items`) and a number (`n`, an int), and returns a new list containing only the first `n` items. If `n` is greater than the length of the list, return the entire list.

*Hint: recall that list slicing uses the syntax `list[start:end]`, where `end` is exclusive (i.e., the item at the `end` index is NOT included). What happens if `end` is larger than the list length?*

**Function to modify in `M2_Lists_solution.py`:**
```python
def get_first_n(items, n):
```

**Example test inputs and correct outputs:**
```python
get_first_n([10, 20, 30, 40, 50], 3)  # should return [10, 20, 30]
get_first_n([10, 20], 5)               # should return [10, 20] (list is shorter than n)
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Lists_tests.py` under the name `test_get_first_n`.

---

## Q4: Find the biggest number in a list

The goal of this function is to find and return the largest number in a list.

Fill in the function body of `find_biggest` that takes a list of `int` numbers (`nums`) and returns the biggest number in the list.

*Hint: You may find it helpful to use built-in sort functions/methods. But be careful! There are built-in functions/methods to sort a list, but one of them changes the list itself, and the other returns a new list that is sorted while leaving the original list unchanged. Make sure you know which is which and write your code accordingly!*

**Function to modify in `M2_Lists_solution.py`:**
```python
def find_biggest(nums):
```

**Example test inputs and correct outputs:**
```python
find_biggest([77, 68, 100, 95])  # should return 100
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Lists_tests.py` under the name `test_find_biggest`.

---

## Q5: Compute the range of values in a list of numbers

The goal of this function is to compute the range (difference between the largest and smallest numbers) from a list of numbers.

Fill in the function body of `compute_range` that takes a list of numbers (`numbers`) and returns the range — the difference between the smallest and largest numbers in the list.

*NOTE: there are at least two possible ways to solve this (one involving sorting, and one involving `min()`/`max()` functions). 1 BONUS point is available if you submit **both** possible solutions. To do this, make two copies of the function stub (it's ok to have the same name; when the tests.py file runs, it will use only the 2nd function).*

**Function to modify in `M2_Lists_solution.py`:**
```python
def compute_range(numbers):
```

**Example test inputs and correct outputs:**
```python
compute_range([7, 7, 7, 7])      # should return 0
compute_range([-5, -3, 0, 5, 8])  # should return 13
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Lists_tests.py` under the name `test_compute_range`.

---

## Q6: Retrieve the nth item from a list

The goal of this function is to safely retrieve an item at a given position in a list, returning an error message if the position is out of bounds.

Fill in the function body of `get_nth_item` that takes a list (`items`) and a position (`psn`, a positive integer or 0), and returns the item at that position in the list. If the position is past the end of the list (i.e., there is no item at that index), return the exact message `"ERROR: list is not that long!"`.

*Hint: remember that Python is super literal! The output message should be **exactly the same** as specified here to pass the test cases. We recommend copy-pasting that message from here into your function.*

**Function to modify in `M2_Lists_solution.py`:**
```python
def get_nth_item(items, psn):
```

**Example test inputs and correct outputs:**
```python
classes = ["INST126", "INST201", "INST311", "INST326", "INST335"]
get_nth_item(classes, 1)  # should return "INST201"
get_nth_item(classes, 6)  # should return "ERROR: list is not that long!"
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Lists_tests.py` under the name `test_get_nth_item`.
