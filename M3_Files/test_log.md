# Test Results - M3_Files
Run at: 2026-05-04 22:12:06
========================================

## Q1: read_text_file
----------------------------------------
SUCCESS: read_text_file('myfile.txt') returned 'In INST126, we learn problem formulation and Python.'
SUCCESS: read_text_file('myfile2.txt') returned 'Hello World'
SUCCESS: read_text_file('myfile3.txt') returned 'Test 3'

Congrats! All 3 test cases passed!

## Q2: read_subdirect
----------------------------------------
SUCCESS: read_subdirect('subfile.txt', 'Subfile') returned 'You accessed the subfile!'
SUCCESS: read_subdirect('myfile4.txt', 'Subfile') returned 'you made it!'
SUCCESS: read_subdirect('myfile5.txt', 'Subfile') returned 'INST126 is the best class'
SUCCESS: read_subdirect('myfile6.txt', 'Subfile2') returned 'Hello again'

Congrats! All 4 test cases passed!

## Q3: file_to_list
----------------------------------------
SUCCESS: file_to_list('listfile.txt') returned ['a\n', 'b\n', 'c\n', 'd\n', 'e\n', 'f\n', 'g']
SUCCESS: file_to_list('listfile2.txt') returned ['apple\n', 'banana\n', 'orange\n', 'kiwi\n', 'pineapple']
SUCCESS: file_to_list('listfile3.txt') returned ['INST123\n', 'INST126\n', 'INST201\n', 'INST326']

Congrats! All 3 test cases passed!

## Q4: filter_lines
----------------------------------------
SUCCESS: filter_lines('filtertest1.txt', 'name') returned ['hello my name is sarah', 'what is your name?']
SUCCESS: filter_lines('filtertest2.txt', 'muffins') returned ['i really like to eat blueberry muffins', 'but also chocolate muffins']
SUCCESS: filter_lines('filtertest1.txt', 'programming') returned ['i like programming']
SUCCESS: filter_lines('filtertest2.txt', 'chocolate') returned ['and chocolate chip cookies', 'but also chocolate muffins']

Congrats! All 4 test cases passed!

## Q5: create_new_file
----------------------------------------
SUCCESS: create_new_file('helloworld.txt', 'Hello world') created file and returned 'Hello world'
SUCCESS: create_new_file('class.txt', 'INST 126') created file and returned 'INST 126'
SUCCESS: create_new_file('message.txt', 'Hey there') created file and returned 'Hey there'

Congrats! All 3 test cases passed!

========================================
## SUMMARY
Total: 17 passed, 0 failed (out of 17 tests)

Excellent work! All tests passed!