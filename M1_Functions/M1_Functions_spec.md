# Programming Component Exercise Module 1: Functions

## Overview

In this assignment, you will practice defining functions in Python, including converting existing code into functions and debugging broken function definitions.

**Files in this folder:**
- `M1_Functions_spec.md` - This file (instructions)
- `M1_Functions_solution.py` - Your solution code (edit this file)
- `M1_Functions_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M1_Functions_solution.py` to fill in the stub functions
3. Run `python M1_Functions_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Important:** Do not change the function names in `solution.py` — the tests rely on these exact names to work correctly.

---

## Q1: Convert code into a function (average)

The goal of this function is to compute the average of two numbers.

The code below computes the average of `x` and `y`:

```python
x = 3
y = 2
avg = (x + y) / 2
```

Convert this code into a function called `average` that takes two parameters and returns their average.

**Function to modify in `M1_Functions_solution.py`:**
```python
def average(x, y):
```

**Example test inputs and correct outputs:**
```python
average(3, 2)   # should return 2.5
average(4, 6)   # should return 5.0
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Functions_tests.py` under the name `test_average`.

---

## Q2: Convert code into a function (string_concat)

The goal of this function is to concatenate two strings together.

The code below concatenates two strings `s1` and `s2`:

```python
s1 = "fun"
s2 = "nily"
joined = s1 + s2
```

Convert this code into a function called `string_concat` that takes two string parameters and returns them concatenated together.

**Function to modify in `M1_Functions_solution.py`:**
```python
def string_concat(s1, s2):
```

**Example test inputs and correct outputs:**
```python
string_concat("fun", "nily")   # should return "funnily"
string_concat("INST", "126")   # should return "INST126"
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Functions_tests.py` under the name `test_string_concat`.

---

## Q3: Fix a broken function (multiply)

The goal of this function is to multiply two numbers together.

There is something wrong with the function definition below. Fix the function so it correctly multiplies two numbers.

```python
def multiply(x, y):
    result = x * y
    return x  # <-- something is wrong here!
```

*Hint: In a well-formed function, the return statement should return the value you computed, not one of the input parameters.*

**Function to modify in `M1_Functions_solution.py`:**
```python
def multiply(x, y):
```

**Example test inputs and correct outputs:**
```python
multiply(2, 5)   # should return 10
multiply(3, 4)   # should return 12
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Functions_tests.py` under the name `test_multiply`.

---

## Q4: Fix another broken function (compute_tip)

The goal of this function is to compute a tip amount given a base amount and a percentage.

There is something wrong with the function definition below. The function is supposed to, given a base amount and a percentage value (between 0 and 100), compute a tip amount for a check.

```python
def compute_tip(x, y):
    tip = base * percentage / 100  # <-- something is wrong here!
    return tip
```

*Hint: In a well-formed function, parameters need to be defined appropriately and match the key variables being manipulated in the body of the function. The parameter names `x` and `y` don't match the variable names used in the body.*

**Function to modify in `M1_Functions_solution.py`:**
```python
def compute_tip(base, percentage):
```

**Example test inputs and correct outputs:**
```python
compute_tip(24, 20)   # should return 4.8 (20% of $24)
compute_tip(18, 23)   # should return 4.14 (23% of $18)
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Functions_tests.py` under the name `test_compute_tip`.

---

## Q5: Fix a function with missing return (square)

The goal of this function is to compute the square of a number (multiply it by itself).

There is something wrong with the function definition below. The function computes the square but doesn't return it!

```python
def square(x):
    result = x * x
    # Oops! Where's the return statement?
```

*Hint: A function needs a `return` statement to send a value back to the caller. Without it, the function returns `None` by default, and your computed value is lost!*

**Function to modify in `M1_Functions_solution.py`:**
```python
def square(x):
```

**Example test inputs and correct outputs:**
```python
square(4)   # should return 16
square(7)   # should return 49
square(0)   # should return 0
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Functions_tests.py` under the name `test_square`.

---

## Q6: Function chaining (double and quadruple)

The goal of this exercise is to practice calling one function from within another function.

Write two functions:

1. `double(x)` - Returns `x` multiplied by 2
2. `quadruple(x)` - Returns `x` multiplied by 4, **by calling `double()` twice**

For `quadruple`, you should NOT just write `x * 4`. Instead, call `double()` on `x`, then call `double()` again on that result. This demonstrates how functions can build on each other.

*Hint: Think about it step by step. If `double(3)` returns `6`, then `double(double(3))` returns `double(6)` which is `12`. That's the same as `3 * 4`!*

**Functions to modify in `M1_Functions_solution.py`:**
```python
def double(x):

def quadruple(x):
```

**Example test inputs and correct outputs:**
```python
double(5)      # should return 10
double(3)      # should return 6
quadruple(5)   # should return 20
quadruple(3)   # should return 12
```

See more test cases and correct outputs in the corresponding tests for these functions in `M1_Functions_tests.py` under the names `test_double` and `test_quadruple`.
