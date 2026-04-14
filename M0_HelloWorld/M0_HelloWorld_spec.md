# Programming Component Exercise Module 0: Hello World

## Overview

Welcome to your first programming exercise! In this assignment, you will practice editing a Python function and running tests to check your work. This is a warm-up exercise to make sure everything is set up correctly.

**Files in this folder:**
- `M0_HelloWorld_spec.md` - This file (instructions)
- `M0_HelloWorld_solution.py` - Your solution code (edit this file)
- `M0_HelloWorld_tests.py` - Tests to check your work
- `scratchpad.py` - A place to experiment with code
- `test_log.md` - Generated when you run tests (shows your results)

**How to complete this assignment:**
1. Read the problem below
2. Edit `M0_HelloWorld_solution.py` to fill in your name
3. Run `python M0_HelloWorld_tests.py` to check your work
4. Review `test_log.md` for detailed feedback

**Important:** Do not change the function name in `solution.py` — the tests rely on this exact name to work correctly.

---

## Q1: Create a greeting

The goal of this function is to create a personalized welcome message for your class.

Edit the `greeting` function so that it returns a welcome message that includes:
1. Your name (hardcoded inside the function)
2. The class name (passed in as a parameter)

The format should be: `"Hello, my name is [YOUR NAME] and I am excited to learn [CLASSNAME]!"`

For example, if your name is "Alice" and the classname is "Python", the function should return:
`"Hello, my name is Alice and I am excited to learn Python!"`

**Function to modify in `M0_HelloWorld_solution.py`:**
```python
def greeting(classname):
```

**What you need to do:**
1. Open `M0_HelloWorld_solution.py`
2. Find the line that says `name = "YOUR NAME HERE"`
3. Replace `"YOUR NAME HERE"` with your actual name (keep the quotes!)
4. Save the file
5. Run the tests to make sure it works

**Example test inputs and correct outputs:**
```python
# If your name is "Alice":
greeting("Python", "INST126")  # should return "Hello, my name is Alice and I am excited to learn Python in INST126!"
```

See more test cases and correct outputs in the corresponding test for this function in `M0_HelloWorld_tests.py` under the name `test_greeting`.
