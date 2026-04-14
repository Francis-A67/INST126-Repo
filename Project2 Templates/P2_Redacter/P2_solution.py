"""
Project 2 - Problem 2: Sensitive word redacter
================================================
Fill in the function below. See P2_spec.md for detailed instructions.
Run P2_tests.py to check your work.

IMPORTANT: Do not change the function name — the tests rely on this exact name.
"""

def sensitive_word_redacter(words, sensitive_words):
    sensitive_set = set(sensitive_words)
    redacted_words = []
    output_msg = ""
    count = 0

    for word in words:
        if word in sensitive_set:
            redacted_words.append("REDACTED")
            count += 1
        else:
            redacted_words.append(word)

    output_msg = f"Redacted {count} instances of sensitive words"

    return redacted_words, output_msg