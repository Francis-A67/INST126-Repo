"""
INST126 Project 1: Expressions, Variables, Functions, and Conditionals
=======================================================================
Choose ONE problem to solve. Fill in the function below for your chosen problem.
See Project1_spec.md for detailed instructions.
Run Project1_tests.py to check your work.

IMPORTANT: Do not change the function names — the tests rely on these exact names.
"""

# Problem 1: Wedding Usher
def wedding_usher(relationship, close_to):
    # Your code here
    if relationship == "family":
        return "front"
    elif relationship == "friend":
        if close_to == "bride":
            return "left"
        elif close_to == "groom":
            return "right"
        else:
            return "front"
    # for fun: handle edge case of someone trying to come in who's not family or friend!
    else:
        return "go away, who invited you??"    
    # pass  # TODO: replace with your solution


# Problem 2: COVID Diagnostic
def diagnose(temperature, cough, runny_nose):
    # Your code here
    pass # TODO: replace with your solution


# Problem 3: Football Touchdown Caller
def touchdown_call(break_plane, manner, both_feet, in_control):
    # Your code here
    pass  # TODO: replace with your solution


# Problem 4: Hero Attack Effect Calculator
def hero_attack(attack, magic, enemy_hero):
    # Your code here
    pass  # TODO: replace with your solution


# Problem 5: Rock Paper Scissors Game
def rock_paper_scissors(player1, player2):
    # Your code here
    # Francis Ametewee, I did not use chat
    result = None

    hash = {
        "rock" : "paper",
        "paper" : "scissors",
        "scissors" : "rock"
    }
    
    if hash[player1] == player2:
        result = "Player 2 wins"
    elif hash[player2] == player1:
        result = "Player 1 wins"
    else:
        result = "Match Draw"
    
    return result
    pass  # TODO: replace with your solution
