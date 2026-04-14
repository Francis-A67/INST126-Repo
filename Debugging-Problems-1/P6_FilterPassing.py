"""
Debugging Practice: Problem 6 - Filter Passing Scores
=====================================================
Intent: Return a list of all scores that are at or above the passing threshold.
"""

def get_passing_scores(scores, threshold):
    passing = []
    for score in scores:
        if score >= threshold:
            passing.append(score)
    
    return passing

all_scores = [85, 42, 92, 78, 55, 95, 61, 88]
result = get_passing_scores(all_scores, 70)
print("Passing scores:", result)
