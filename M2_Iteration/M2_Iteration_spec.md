# Programming Component Exercise Module 2: Iteration

## Overview

In this assignment, you will practice working with loops (iteration) to solve problems involving accumulation, transformation, filtering, and counting.

**Files in this folder:**
- `M2_Iteration_spec.md` - This file (instructions)
- `M2_Iteration_solution.py` - Your solution code (edit this file)
- `M2_Iteration_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M2_Iteration_solution.py` to fill in the stub functions
3. **Save** `M2_Iteration_solution.py`, then run `python M2_Iteration_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Common gotchas:**
- **No output from `solution.py`?** That's expected — it only *defines* your functions, it doesn't call them. To test your functions, save `solution.py` and then run `tests.py`, which imports and calls your functions. If you want to experiment interactively, use `scratchpad.py`.
- **Don't rename files or functions.** Do not change the filename for `solution.py` or the function names in it — the tests rely on these exact names to work correctly.
- **List order matters.** The tests compare lists using `==`, which checks both the **content** and the **order** of elements. For example, `[1, 2, 3]` and `[3, 2, 1]` are NOT considered equal. Make sure your functions return elements in the expected order.

---

## Q1: Speed up a car until it is at least a minimum speed

The goal of this function is to incrementally increase a car's speed until it reaches at least a specified minimum speed.

Fill in the function body of `accelerate_to_target_speed` that takes two parameters: `current_speed` and `min_speed`. The function should add speed in increments of 1 to the current speed until it is at least the minimum speed, and then return the modified speed. If the current speed is already at least as fast as the minimum speed, don't add anything — just return the current speed as is.

**Function to modify in `M2_Iteration_solution.py`:**
```python
def accelerate_to_target_speed(current_speed, min_speed):
```

**Example test inputs and correct outputs:**
```python
accelerate_to_target_speed(32, 45)  # should return 45
accelerate_to_target_speed(67, 60)  # should return 67 (already at or above min_speed)
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Iteration_tests.py` under the name `test_accelerate_to_target_speed`.

---

## Q2: Transform data in a list

The goal of this function is to create a new list where every number from an original list has been multiplied by a constant.

Fill in the function body of `transform_numbers` that takes a list of `int` numbers (`nums`) and a `multiplier` (`int`), and returns a new list where each number from the original list is multiplied by the multiplier.

To do this, you need to:
1. Create a new empty list `transformed_nums` to hold the transformed numbers
2. Iterate through the original list: at each step, multiply the number by the `multiplier` constant, and then add it to the `transformed_nums` list
3. Return the transformed numbers list

**Function to modify in `M2_Iteration_solution.py`:**
```python
def transform_numbers(nums, multiplier):
```

**Example test inputs and correct outputs:**
```python
transform_numbers([3, 2, 6], 2)  # should return [6, 4, 12]
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Iteration_tests.py` under the name `test_transform_numbers`.

---

## Q3: Filter a list

The goal of this function is to extract only the even numbers from a list of numbers. This is the filtering pattern we discuss in class.

Fill in the function body of `findEven` that takes a list of `int` numbers (`nums`) and returns a new list containing only the even numbers from the original list.

To do this, your function needs to:
1. Define a new empty list `even_nums` to hold the even numbers
2. Iterate through the input list: at each step, check if the number is even, and add it to the `even_nums` list if so
3. Return the `even_nums` list

**Function to modify in `M2_Iteration_solution.py`:**
```python
def findEven(nums):
```

**Example test inputs and correct outputs:**
```python
findEven([2, 4, 65, 67, 89, 87, 88, 90, 23, 34])  # should return [2, 4, 88, 90, 34]
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Iteration_tests.py` under the name `test_findEven`.

---

## Q4: Counting

The goal of this function is to count how many odd numbers are in a list.

Fill in the function body of `countOdd` that takes a list of `int` numbers (`nums`) and returns the count of odd numbers in that list.

To do this, your function needs to:
1. Define a new variable `num_odd` to hold the count of odd numbers, initialized to 0
2. Iterate through the input list: at each step, check if the number is odd, and increment `num_odd` by 1 if so
3. Return the `num_odd` variable

**Function to modify in `M2_Iteration_solution.py`:**
```python
def countOdd(nums):
```

**Example test inputs and correct outputs:**
```python
countOdd([2, 4, 65, 67, 89, 87, 88, 90, 22, 34])  # should return 3
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Iteration_tests.py` under the name `test_countOdd`.

---

## Q5: Combine two parallel lists into one

The goal of this function is to combine information from two lists of equal length into a single list of pairs, using coordinated iteration.

Fill in the function body of `combine_names_scores` that takes two lists of equal length — `names` (a list of strings) and `scores` (a list of ints) — and returns a new list of lists, where each sublist contains the corresponding name and score (e.g., `["Alice", 95]`).

To do this, you need to:
1. Create a new empty list to hold the combined pairs
2. Use `range(len(...))` to iterate through both lists by index, so you can access the corresponding items from each list at the same position
3. At each step, create a list with the name and score, and add it to the output list
4. Return the output list

*Hint: this is the coordinated iteration pattern from class. You need `range(len())` because you're iterating over two lists at the same time, using the same index to access both.*

*NOTE: there is also a built-in Python function called `zip()` that can simplify coordinated iteration. 1 BONUS point is available if you submit **both** possible solutions (one using `range(len())` and one using `zip()`). To do this, make two copies of the function stub (it's ok to have the same name; when the tests.py file runs, it will use only the 2nd function).*

**Function to modify in `M2_Iteration_solution.py`:**
```python
def combine_names_scores(names, scores):
```

**Example test inputs and correct outputs:**
```python
combine_names_scores(["Alice", "Bob"], [95, 87])
# should return [["Alice", 95], ["Bob", 87]]
```

See more test cases and correct outputs in the corresponding test for this function in `M2_Iteration_tests.py` under the name `test_combine_names_scores`.
