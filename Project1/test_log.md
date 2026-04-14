# Test Results - Project 1
Run at: 2026-03-02 22:30:50
========================================

Note: You only need to complete ONE problem.
Other problems will show errors until you implement them.

## Problem 1: wedding_usher
----------------------------------------
SUCCESS: wedding_usher("family", "bride") returned "front"
SUCCESS: wedding_usher("family", "groom") returned "front"
SUCCESS: wedding_usher("family", "both") returned "front"
SUCCESS: wedding_usher("friend", "bride") returned "left"
SUCCESS: wedding_usher("friend", "groom") returned "right"
SUCCESS: wedding_usher("friend", "both") returned "front"

Congrats! All 6 test cases passed!

## Problem 2: diagnose
----------------------------------------
ERROR: diagnose(99, False, True) - Expected "probablyNo", got "None"
ERROR: diagnose(101, True, True) - Expected "probablyNo", got "None"
ERROR: diagnose(101, True, False) - Expected "probablyYes", got "None"
ERROR: diagnose(101, False, False) - Expected "possiblyYes", got "None"
ERROR: diagnose(99, True, False) - Expected "possiblyYes", got "None"
ERROR: diagnose(100, True, False) - Expected "possiblyYes", got "None"
ERROR: diagnose(100, False, False) - Expected "probablyNo", got "None"
ERROR: diagnose(99, False, False) - Expected "probablyNo", got "None"

0 passed, 8 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Problem 3: touchdown_call
----------------------------------------
ERROR: touchdown_call(False, "run", True, True) - Expected False, got None
ERROR: touchdown_call(False, "catch", True, True) - Expected False, got None
ERROR: touchdown_call(True, "run", True, True) - Expected True, got None
ERROR: touchdown_call(True, "run", False, False) - Expected True, got None
ERROR: touchdown_call(True, "run", True, False) - Expected True, got None
ERROR: touchdown_call(True, "catch", True, True) - Expected True, got None
ERROR: touchdown_call(True, "catch", True, False) - Expected False, got None
ERROR: touchdown_call(True, "catch", False, True) - Expected False, got None
ERROR: touchdown_call(True, "catch", False, False) - Expected False, got None

0 passed, 9 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Problem 4: hero_attack
----------------------------------------
ERROR: hero_attack("special", True, False) - Expected "super_effective", got "None"
ERROR: hero_attack("normal", True, False) - Expected "effective", got "None"
ERROR: hero_attack("special", False, False) - Expected "effective", got "None"
ERROR: hero_attack("normal", False, False) - Expected "somewhat_effective", got "None"
ERROR: hero_attack("special", True, True) - Expected "effective", got "None"
ERROR: hero_attack("special", False, True) - Expected "somewhat_effective", got "None"
ERROR: hero_attack("normal", True, True) - Expected "ineffective", got "None"
ERROR: hero_attack("normal", False, True) - Expected "ineffective", got "None"

0 passed, 8 failed.
(If you see 'got None', the function may not be returning a value yet.)

## Problem 5: rock_paper_scissors
----------------------------------------
SUCCESS: rock_paper_scissors("rock", "paper") returned "Player 2 wins"
SUCCESS: rock_paper_scissors("rock", "scissors") returned "Player 1 wins"
SUCCESS: rock_paper_scissors("rock", "rock") returned "Match Draw"
SUCCESS: rock_paper_scissors("paper", "rock") returned "Player 1 wins"
SUCCESS: rock_paper_scissors("paper", "scissors") returned "Player 2 wins"
SUCCESS: rock_paper_scissors("paper", "paper") returned "Match Draw"
SUCCESS: rock_paper_scissors("scissors", "rock") returned "Player 2 wins"
SUCCESS: rock_paper_scissors("scissors", "paper") returned "Player 1 wins"
SUCCESS: rock_paper_scissors("scissors", "scissors") returned "Match Draw"

Congrats! All 9 test cases passed!

========================================
## SUMMARY
Total: 15 passed, 25 failed (out of 40 tests)

You've made progress! Review the errors above for any problems you're working on.