# Problem 4: Rock paper scissors

Write a function `rock_paper_scissors` that takes two lists of moves (one per player) and determines the overall winner.

**Inputs:**
- `player_1_moves` (`list`) - a list of moves for player 1 (`"R"`, `"P"`, or `"S"`)
- `player_2_moves` (`list`) - a list of moves for player 2 (same length as player 1's list)

**Returns:**
- `output_msg` (`str`) - a message declaring the winner:
  - If one player wins: `"Player X wins, with N wins to Y wins for Player Z"`
  - If it's a draw: `"Draw! Each player has N apiece"`

**Rules:**
1. Paper beats rock
2. Rock beats scissors
3. Scissors beats paper
4. Same moves are a tie — no win/loss for either player

**Function to modify in `P4_solution.py`:**
```python
def rock_paper_scissors(player_1_moves, player_2_moves):
```

**Example:**
```python
rock_paper_scissors(["R", "S", "P", "S", "S", "R", "P"], ["S", "S", "R", "R", "P", "S", "P"])
# should return: "Player 1 wins, with 4 wins to 1 wins for Player 2"
```

See test cases in `P4_tests.py` for more examples.
