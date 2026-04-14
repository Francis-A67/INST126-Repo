# Project 2: Lists, Iteration, and Strings

## Overview

Choose **one** of the following problems to solve. Each problem is in its own subfolder with its own spec, solution file, tests, and scratchpad.

You may attempt more than one if you want, but if you do, please indicate in your submission comment on ELMS which one you want to count for your grade.

## Problems

| Folder | Problem | Description |
|--------|---------|-------------|
| `P1_WordTrimmer/` | Word trimmer | Truncate words that exceed a character limit |
| `P2_Redacter/` | Sensitive word redacter | Replace sensitive words with "REDACTED" |
| `P3_EmailFilter/` | Email blocked user filter | Filter out emails from blocked usernames |
| `P4_RockPaperScissors/` | Rock paper scissors | Determine the winner of a multi-round game |
| `P5_DataCleaner/` | Data cleaner | Clean messy sales records and find the highest/lowest valid sales |

## How to complete this assignment

1. Pick one problem and open its subfolder
2. Read the `PX_spec.md` for detailed instructions (where X is the problem number)
3. Edit `PX_solution.py` to fill in the function
4. **Save** `PX_solution.py`, then run `python PX_tests.py` to check your work
5. Review `PX_test_log.md` for detailed feedback on each test case

## Common gotchas

- **No output from `PX_solution.py`?** That's expected — it only *defines* your function, it doesn't call it. To test your function, save `PX_solution.py` and then run `PX_tests.py`, which imports and calls your function. If you want to experiment interactively, use `PX_scratchpad.py`.
- **Don't rename files or functions.** Do not change the filenames or the function names in them — the tests rely on these exact names to work correctly.
- **List order matters.** The tests compare lists using `==`, which checks both the **content** and the **order** of elements. For example, `[1, 2, 3]` and `[3, 2, 1]` are NOT considered equal. Make sure your function returns elements in the expected order.
