# Test Results - Problem 5: Data cleaner
Run at: 2026-03-01 20:54:33
========================================

## Problem 5: summarize_sales_records
----------------------------------------
ERROR: summarize_sales_records(['$1,000', '$5,000', '$10,000']) - Expected 'Highest sale was $10000; Lowest sale was $1000', got 'None'
ERROR: summarize_sales_records(['$500', '$15,000', '-$200', '$2,000']) - Expected 'Highest sale was $2000; Lowest sale was $500', got 'None'
ERROR: summarize_sales_records(['$12,000', '$10,000', '$8,000']) - Expected 'Highest sale was $10000; Lowest sale was $8000', got 'None'
ERROR: summarize_sales_records(['$100', '$1,000', '$3,500', '$0', '$-10']) - Expected 'Highest sale was $3500; Lowest sale was $100', got 'None'
ERROR: summarize_sales_records(['$0', '$-500', '$7,000', '$9,999']) - Expected 'Highest sale was $9999; Lowest sale was $7000', got 'None'

0 passed, 5 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 0 passed, 5 failed (out of 5 tests)

5 test(s) need attention. Review the errors above and update your P5_solution.py file.