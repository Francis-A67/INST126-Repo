# Programming Component Exercise Module 1: Conditionals

## Overview

In this assignment, you will practice writing conditional logic in Python, including simple if statements, chained conditionals, and complex Boolean expressions.

**Files in this folder:**
- `M1_Conditionals_spec.md` - This file (instructions)
- `M1_Conditionals_solution.py` - Your solution code (edit this file)
- `M1_Conditionals_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read each problem below
2. Edit `M1_Conditionals_solution.py` to fill in the stub functions
3. Run `python M1_Conditionals_tests.py` to check your work
4. Review `test_log.md` for detailed feedback on each test case

**Important:** Do not change the function names in `solution.py` — the tests rely on these exact names to work correctly.

---

## Q1: Test if a number is even

The goal of this function is to determine whether a given number is even.

Write a function called `is_even` that takes a number as input and returns `True` if the number is even, and `False` if it's odd.

*Hint: Even numbers are divisible by 2 (without a remainder). Is there an operator that can produce the remainder of a division operation?*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def is_even(num):
```

**Example test inputs and correct outputs:**
```python
is_even(8)   # should return True
is_even(7)   # should return False
is_even(0)   # should return True
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_is_even`.

---

## Q2: Speeding ticket algorithm

The goal of this function is to determine whether a driver should get a ticket, a grace warning, or is okay based on their speed.

Write a function called `speeding_ticket` that takes an observed speed and a speed limit as inputs, and returns:
- `"ok"` if at or below the speed limit
- `"grace"` if over, but no more than 10 over the speed limit
- `"ticket"` if more than 10 over the speed limit

*Hint: You may find a chained conditional pattern (if/elif/else) helpful. A nested conditional pattern may also make sense.*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def speeding_ticket(speed, limit):
```

**Example test inputs and correct outputs:**
```python
speeding_ticket(35, 55)   # should return "ok" (under limit)
speeding_ticket(62, 55)   # should return "grace" (7 over, within 10)
speeding_ticket(73, 55)   # should return "ticket" (18 over)
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_speeding_ticket`.

---

## Q3: A complex Boolean expression

The goal of this function is to filter numbers that meet multiple conditions simultaneously.

Write a function called `complex_boolean_numfilter` that checks whether an input number is **BOTH**:
1. An odd number, **AND**
2. Greater than 3 **AND** less than 73

Return `True` if both conditions are met, `False` otherwise.

*Hint: You may need to use parentheses to appropriately group your Boolean expressions, and combine them with `and`.*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def complex_boolean_numfilter(x):
```

**Example test inputs and correct outputs:**
```python
complex_boolean_numfilter(5)    # should return True (odd, and between 3 and 73)
complex_boolean_numfilter(16)   # should return False (even)
complex_boolean_numfilter(1)    # should return False (odd, but not > 3)
complex_boolean_numfilter(75)   # should return False (odd, but not < 73)
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_complex_boolean_numfilter`.

---

## Q4: Check if a day is a weekend

The goal of this function is to determine whether a given day is a weekend day using the `or` operator.

Write a function called `is_weekend` that takes a day name (string) as input and returns `True` if the day is "Saturday" OR "Sunday", and `False` otherwise.

You can assume the input will always be a valid day name in title case (e.g., "Monday", "Tuesday", etc.).

*Hint: Use the `or` operator to check if either condition is true.*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def is_weekend(day):
```

**Example test inputs and correct outputs:**
```python
is_weekend("Saturday")   # should return True
is_weekend("Sunday")     # should return True
is_weekend("Monday")     # should return False
is_weekend("Friday")     # should return False
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_is_weekend`.

---

## Q5: Check if you can register for a class

The goal of this function is to practice using the `not` operator to negate Boolean values.

Write a function called `can_register` that determines if a student can register for a class based on two conditions.

A student can register if:
- The class is NOT full, **AND**
- Registration is NOT closed

The parameters are:
- `is_full` (bool): whether the class is full
- `is_closed` (bool): whether registration is closed

Return `True` if they can register, `False` otherwise.

*Hint: Use the `not` operator to negate each Boolean parameter, then combine with `and`.*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def can_register(is_full, is_closed):
```

**Example test inputs and correct outputs:**
```python
can_register(False, False)   # should return True (not full, not closed)
can_register(True, False)    # should return False (class is full)
can_register(False, True)    # should return False (registration closed)
can_register(True, True)     # should return False (both full and closed)
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_can_register`.

---

## Q6: Determine if someone can ride a rollercoaster

The goal of this function is to practice combining `and` with `or` in a compound Boolean expression.

Write a function called `can_ride_rollercoaster` that determines if someone can ride based on height and whether they have an adult with them.

The rules are:
- If you are at least 48 inches tall, you can ride alone
- If you are at least 36 inches tall AND have an adult with you, you can ride
- Otherwise, you cannot ride

The parameters are:
- `height` (int): height in inches
- `with_adult` (bool): whether an adult is accompanying

Return `True` if they can ride, `False` otherwise.

*Hint: Think about this as: (tall enough alone) OR (tall enough to ride with adult AND has adult)*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def can_ride_rollercoaster(height, with_adult):
```

**Example test inputs and correct outputs:**
```python
can_ride_rollercoaster(50, False)   # should return True (tall enough alone)
can_ride_rollercoaster(40, True)    # should return True (with adult, meets min)
can_ride_rollercoaster(40, False)   # should return False (not tall enough alone)
can_ride_rollercoaster(30, True)    # should return False (too short even with adult)
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_can_ride_rollercoaster`.

---

## BONUS Q7: Check if a day is a workday (0.5 pts)

The goal of this function is to practice using `not` to negate a compound Boolean expression.

Write a function called `is_workday` that takes a day name (string) as input and returns `True` if the day is a workday (i.e., NOT a weekend), and `False` otherwise.

A day is a workday if it is NOT Saturday AND NOT Sunday.

*Hint: Think about how you can use `not` to negate the logic from Q4 (is_weekend). You could also solve this by negating each weekend day check separately.*

**Function to modify in `M1_Conditionals_solution.py`:**
```python
def is_workday(day):
```

**Example test inputs and correct outputs:**
```python
is_workday("Monday")     # should return True
is_workday("Friday")     # should return True
is_workday("Saturday")   # should return False
is_workday("Sunday")     # should return False
```

See more test cases and correct outputs in the corresponding test for this function in `M1_Conditionals_tests.py` under the name `test_is_workday`.
