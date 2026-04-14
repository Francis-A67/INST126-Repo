# Project 1: Expressions, Variables, Functions, and Conditionals

## Overview

Choose **ONLY ONE** of the problems below to solve. You may attempt more if you want, but if you do, please indicate in your submission comment on ELMS which one you want to count for your grade. We will only have time to grade and give detailed feedback on one problem per person.

**Files in this folder:**
- `Project1_spec.md` - This file (instructions)
- `Project1_solution.py` - Your solution code (edit this file)
- `Project1_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code (optional, use as you like)
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this project:**
1. Read all five problems below
2. Choose ONE problem to solve
3. Edit `Project1_solution.py` to fill in the function for your chosen problem
4. Run `python Project1_tests.py` to check your work
5. Review `log.md` for detailed feedback on each test case
6. Complete the metacognition questions at the bottom of this file before submitting

**Important:** Do not change the function names in `solution.py` — the tests rely on these exact names to work correctly.

---

## Problem 1: Wedding Usher

The goal of this function is to determine seating location for wedding guests based on their relationship and connection to the couple.

Write a function called `wedding_usher` that returns a seat location (`"front"`, `"left"`, or `"right"`) depending on these parameters:
- `relationship` (str): whether you're `"friend"` or `"family"`
- `close_to` (str): whether you're closest to the `"bride"`, `"groom"`, or `"both"`

Here is the mapping of cases to decisions:
- **family** → `"front"` (no matter if close to bride, groom, or both)
- **friend** of **bride** → `"left"`
- **friend** of **groom** → `"right"`
- **friend** of **both** → `"front"`

**Function to modify in `Project1_solutions.py`:**
```python
def wedding_usher(relationship, close_to):
```

**Example correct output (more specified in `Project1_tests.py`):**
```python
wedding_usher("family", "bride")   # should return "front"
wedding_usher("friend", "groom")   # should return "right"
```

See more test cases and correct outputs in the corresponding test for this function in `Project1_tests.py` under the name `test_wedding_usher`.

---

## Problem 2: COVID Diagnostic

The goal of this function is to make a tentative diagnosis based on presenting symptoms.

Write a function called `diagnose` that returns a diagnosis (`"probablyNo"`, `"possiblyYes"`, or `"probablyYes"`) based on a presenting set of symptoms.

The symptoms (parameters) are:
- `temperature` (int): what is your temperature?
- `cough` (bool): do you have a cough?
- `runny_nose` (bool): do you have a runny nose?

The conditions and outcomes are (check in this order):
1. **Runny nose?** → If `runny_nose` is `True`, return `"probablyNo"` (runny nose suggests it's not COVID)
2. **Fever AND cough?** → If temperature is above 100 AND there is a cough, return `"probablyYes"`
3. **Fever only (no cough)?** → If temperature is above 100 but there is no cough, return `"possiblyYes"`
4. **Cough only (no fever)?** → If there is a cough but no fever, return `"possiblyYes"`
5. **No symptoms?** → If none of the above conditions are met, return `"probablyNo"`

Note: "above 100" means strictly greater than 100 (so 100 itself is not considered a fever).

*NOTE: These conditions are made up for this exercise — the reality is far more complex!*

**Function to modify in `Project1_solutions.py`:**
```python
def diagnose(temperature, cough, runny_nose):
```

**Example test inputs and correct outputs:**
```python
diagnose(101, True, False)   # should return "probablyYes"
diagnose(99, True, False)    # should return "possiblyYes"
diagnose(99, False, True)    # should return "probablyNo"
```

See more test cases and correct outputs in the corresponding test for this function in `Project1_tests.py` under the name `test_diagnose`.

---

## Problem 3: Football Touchdown Caller

The goal of this function is to determine whether a play results in a touchdown based on football rules.

Write a function called `touchdown_call` that returns `True` (touchdown!) or `False` (not a touchdown) based on the rules of football.

Per football rules, you can score a touchdown by running the ball in or catching a pass in the endzone. If you're running, the ball only has to "break the plane" (i.e., cross the endzone line). But if you're catching, there are more requirements in addition to breaking the plane: 1) both feet have to touch the ground AND 2) the ball must be "in control" of the receiver; if either of these conditions is not met, then it's not a touchdown.

The parameters are:
- `break_plane` (bool): did the ball "break the plane" (i.e., enter the end zone)?
- `manner` (str): how did the ball enter the end zone? `"run"` or `"catch"`?
- `both_feet` (bool): were both feet on the ground at the time of the call?
- `in_control` (bool): did the player "have control" of the ball at the time of the call?

Logic:
- If the ball didn't break the plane → `False`
- If manner is `"run"` and ball broke the plane → `True`
- If manner is `"catch"` and ball broke the plane AND both feet down AND in control → `True`
- Otherwise → `False`

**Function to modify in `Project1_solutions.py`:**
```python
def touchdown_call(break_plane, manner, both_feet, in_control):
```

**Example test inputs and correct outputs:**
```python
touchdown_call(True, "run", False, False)    # should return True
touchdown_call(True, "catch", True, True)    # should return True
touchdown_call(True, "catch", True, False)   # should return False
```

See more test cases and correct outputs in the corresponding test for this function in `Project1_tests.py` under the name `test_touchdown_call`.

---

## Problem 4: Hero Attack Effect Calculator

The goal of this function is to calculate how effective a hero's attack is against an enemy.

Write a function called `hero_attack` that returns the effectiveness of an attack (`"super_effective"`, `"effective"`, `"somewhat_effective"`, or `"ineffective"`).

The parameters are:
- `attack` (str): `"normal"` or `"special"` attack
- `magic` (bool): does the attack use magic?
- `enemy_hero` (bool): is the enemy a "hero"?

The conditions and outcomes are:

**If your enemy is NOT a hero:**
- Special attack with magic → `"super_effective"`
- Normal magic attack OR special non-magical attack → `"effective"`
- Normal non-magical attack → `"somewhat_effective"`

**If your enemy IS a hero:**
- Special attack with magic → `"effective"`
- Special attack without magic → `"somewhat_effective"`
- Any normal attack (with or without magic) → `"ineffective"`

**Function to modify in `Project1_solutions.py`:**
```python
def hero_attack(attack, magic, enemy_hero):
```

**Example test inputs and correct outputs:**
```python
hero_attack("special", True, False)   # should return "super_effective"
hero_attack("normal", False, True)    # should return "ineffective"
```

See more test cases and correct outputs in the corresponding test for this function in `Project1_tests.py` under the name `test_hero_attack`.

---

## Problem 5: Rock Paper Scissors Game

The goal of this function is to determine the winner of a rock-paper-scissors game.

Write a function called `rock_paper_scissors` that returns the result (`"Player 1 wins"`, `"Player 2 wins"`, or `"Match Draw"`) between two players.

The parameters are:
- `player1` (str): Player 1's choice (`"rock"`, `"paper"`, or `"scissors"`)
- `player2` (str): Player 2's choice (`"rock"`, `"paper"`, or `"scissors"`)

The conditions and outcomes are:
- `player1` chooses "rock" and `player2` chooses "paper" → `"Player 2 wins"`
- `player1` chooses "rock" and `player2` chooses "scissors" → `"Player 1 wins"`
- `player1` chooses "rock" and `player2` chooses "rock" → `"Match Draw"`
- `player1` chooses "paper" and `player2` chooses "rock" → `"Player 1 wins"`
- `player1` chooses "paper" and `player2` chooses "scissors" → `"Player 2 wins"`
- `player1` chooses "paper" and `player2` chooses "paper" → `"Match Draw"`
- `player1` chooses "scissors" and `player2` chooses "rock" → `"Player 2 wins"`
- `player1` chooses "scissors" and `player2` chooses "paper" → `"Player 1 wins"`
- `player1` chooses "scissors" and `player2` chooses "scissors" → `"Match Draw"`

**Function to modify in `Project1_solutions.py`:**
```python
def rock_paper_scissors(player1, player2):
```

**Example test inputs and correct outputs:**
```python
rock_paper_scissors("rock", "paper")      # should return "Player 2 wins"
rock_paper_scissors("scissors", "paper")  # should return "Player 1 wins"
```

See more test cases and correct outputs in the corresponding test for this function in `Project1_tests.py` under the name `test_rock_paper_scissors`.
