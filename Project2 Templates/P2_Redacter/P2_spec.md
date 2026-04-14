# Problem 2: Sensitive word redacter

Write a function `sensitive_word_redacter` that takes a list of words and a list of sensitive words, and replaces each sensitive word with `"REDACTED"`.

**Inputs:**
- `words` (`list`) - a list of words (strings)
- `sensitive_words` (`list`) - a list of sensitive words to redact

**Returns (two values):**
1. `redacted_words` (`list`) - a new list where each word that appears in the sensitive words list is replaced with `"REDACTED"`
2. `output_msg` (`str`) - a message summarizing how many words were redacted, in this exact template: `"Redacted N instances of sensitive words"` (where N is the number of words redacted).

**Function to modify in `P2_solution.py`:**
```python
def sensitive_word_redacter(words, sensitive_words):
```

**Example:**
```python
sensitive_word_redacter(['she', 'sells', 'sea-shells'], ['she', 'sea-shells'])
# should return:
# (['REDACTED', 'sells', 'REDACTED'], "Redacted 2 instances of sensitive words")
```

**Assumptions:** You may assume that all words and sensitive words are in the same (lowercase) case. See test cases for examples.

**Bonus (1 pt):** Write your code to be robust to different cases by normalizing strings before comparing them (e.g., so that `"She"` would still match `"she"` in the sensitive words list). Note: the provided test cases don't cover this — you'll need to write your own example test inputs in `P2_scratchpad.py` to verify your bonus implementation works.

See test cases in `P2_tests.py` for more examples.
