# Problem 5: Data cleaner

Write a function `summarize_sales_records` that takes a list of "dirty" sales records (as strings like `"$1,000"`), screens out extreme values (negative values or above $10,000), and returns a summary of the highest and lowest valid sales.

**Inputs:**
- `sales_records` (`list`) - a list of sales record strings (e.g., `"$500"`, `"$1,000,000"`, `"$-90"`)

**Returns:**
- `output_msg` (`str`) - a message in the format: `"Highest sale was $N; Lowest sale was $M"`, where N and M are integers (no decimal places).

Note: The sales records are strings that need to be converted to numbers. You'll need to remove the `$` and any commas before converting. Values less than $0 (negative) or greater than $10,000 are "extreme" and should be excluded. ($0 and $10,000 are both valid.)

**Function to modify in `P5_solution.py`:**
```python
def summarize_sales_records(sales_records):
```

**Example:**
```python
summarize_sales_records(["$1,000,000", "$-90", "$50", "$153", "$22", "$265", "$500,000"])
# should return: "Highest sale was $265; Lowest sale was $22"
```

**Assumptions:** You may assume that all sales records are integers in a consistent format (`"$"` currency prefix, with one or more `","` separators for thousands), and there are no blank entries.

**Bonus (1 pt):** Write your code to be robust to blank entries (e.g., `""` or `" "`) by skipping them instead of crashing. Note: the provided test cases don't cover this — you'll need to write your own example test inputs in `P5_scratchpad.py` to verify your bonus implementation works.

See test cases in `P5_tests.py` for more examples.
