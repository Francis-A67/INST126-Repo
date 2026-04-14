# Problem 1: Word trimmer

Write a function `clean_words` that takes a list of words and a character length limit, and returns a "cleaned" list plus a summary message.

**Inputs:**
- `words` (`list`) - a list of words (strings) of varying length
- `M` (`int`) - the character length limit

**Returns (two values):**
1. `truncated_words` (`list`) - a cleaned list of words: if a word's length is greater than the character limit M, truncate it to M characters and add `"..."` at the end. Otherwise, the word remains unchanged.
2. `output_msg` (`str`) - a message summarizing how many words were truncated, in this exact template: `"Truncated N words that were over the character limit"` (where N is the number of words truncated).

**Function to modify in `P1_solution.py`:**
```python
def clean_words(words, M):
```

**Example:**
```python
clean_words(["apple", "banana", "elephant"], 5)
# should return:
# (["apple", "banan...", "eleph..."], "Truncated 2 words that were over the character limit")
```

See test cases in `P1_tests.py` for more examples.
