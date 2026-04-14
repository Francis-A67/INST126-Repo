# Programming Component Exercise Module 1: Variables and Expressions

## Overview

In this assignment, you will practice working with variables, expressions, and basic data type conversions in Python.

**Files in this folder:**
- `M1_VariablesExpressions_spec.md` - This file (instructions)
- `M1_VariablesExpressions_solution.py` - Your solution code (edit this file)
- `M1_VariablesExpressions_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M1_VariablesExpressions_solution.py` to fill in the stub functions
3. Run `python M1_VariablesExpressions_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Important:** Do not change the function names in `solution.py` — the tests rely on these exact names to work correctly. You can see why in the top of the `tests.py` file, where the functions are imported from your `solutions.py` file, assuming the original function names that were in `solution.py`.

---

## Q1: Add two numbers

The goal of this function is to compute the sum of any two numbers.

Fill in the function body of `addition_function` that takes in two numbers and returns their sum.

You can assume that the inputs will always be numbers (integers or floats).

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def addition_function(x, y):
```

**Example test inputs and correct outputs:**
```python
addition_function(2, 3)  # should return 5
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_addition_function`.

---

## Q2: Increase the length of a string by one character

The goal of this function is to take a string and extend it by exactly one character.

Fill in the function body of `extend_string` that takes a string and returns a new string that is one character longer than the input.

You can add any character you like to the string, just make sure the string that comes out of the function is one character longer than the input string.

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def extend_string(s):
```

**Example test inputs and correct outputs:**
```python
extend_string("hello")  # should return a string of length 6 (e.g., "hellox")
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_extend_string`.

---

## Q3: Write a function that decreases a number by a variable amount

The goal of this function is to subtract a specified amount from a number.

Fill in the function body of `decrement_number` that takes two parameters: `input_num` and `amount`. The result should be a number that is *smaller* than `input_num` by `amount`.

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def decrement_number(input_num, amount):
```

**Example test inputs and correct outputs:**
```python
decrement_number(10, 3)  # should return 7
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_decrement_number`.

---

## Q4: Add (in the math sense) two numbers that are represented initially as *strings*

The goal of this function is to perform numeric addition on two values that are given as strings, returning an integer result.

Fill in the function body of `string_math` that takes two parameters: `x` and `y` (each may or may not be a string representation of a number), and returns an int that is the sum of the two numbers.

*Hint: remember what operators work for what data types, and that you can convert data types to other data types*

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def string_math(x, y):
```

**Example test inputs and correct outputs:**
```python
string_math("3", "5")  # should return 8 (not "35")
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_string_math`.

---

## Q5: Check if a number is even

The goal of this function is to determine whether a given integer is even (divisible by 2 with no remainder).

Fill in the function body of `is_even` that takes one parameter `n` (an integer) and returns `True` if `n` is even, and `False` if `n` is odd.

*Hint: the modulo operator `%` gives you the remainder after division. What is the remainder when you divide an even number by 2?*

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def is_even(n):
```

**Example test inputs and correct outputs:**
```python
is_even(4)  # should return True
is_even(7)  # should return False
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_is_even`.

---

## Q6: Compute total cost with tax

The goal of this function is to calculate the total cost of a purchase, including tax.

Fill in the function body of `compute_total_cost` that takes three parameters:
- `price`: the price of a single item
- `quantity`: how many items are being purchased
- `tax_rate`: the tax rate as a decimal (e.g., 0.06 for 6% tax)

The function should return the total cost: the subtotal (price × quantity) plus the tax applied to that subtotal.

*Hint: think about the order of operations. You need to compute the subtotal first, then add the tax.*

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def compute_total_cost(price, quantity, tax_rate):
```

**Example test inputs and correct outputs:**
```python
compute_total_cost(10, 2, 0.05)  # should return 21.0 (subtotal $20 + $1 tax)
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_compute_total_cost`.

---

## Q7: Check if a score is a passing grade

The goal of this function is to determine whether a given score represents a passing grade.

Fill in the function body of `is_passing_grade` that takes one parameter `score` (a number) and returns `True` if the score is at least 60, and `False` otherwise.

*Hint: use an appropriate comparison operator to compare the score to the passing threshold.*

**Function to modify in `M1_VariablesExpressions_solution.py`:**
```python
def is_passing_grade(score):
```

**Example test inputs and correct outputs:**
```python
is_passing_grade(75)  # should return True
is_passing_grade(59)  # should return False
is_passing_grade(60)  # should return True
```

See more test cases and correct outputs in the corresponding test for this function in `M1_VariablesExpressions_tests.py` under the name `test_is_passing_grade`.
