# Test Results - M3_Dictionaries
Run at: 2026-04-27 22:23:48
========================================

## Q1: create_dictionary
----------------------------------------
SUCCESS: create_dictionary('a', 'b') returned {'a': 'b'}
SUCCESS: create_dictionary(0, 'b') returned {0: 'b'}
SUCCESS: create_dictionary(0, 6) returned {0: 6}
SUCCESS: create_dictionary('apples', 10) returned {'apples': 10}

Congrats! All 4 test cases passed!

## Q2: find_key
----------------------------------------
SUCCESS: find_key({'smartphone_brand': 'Apple'}, 'smartphone_brand') returned True
SUCCESS: find_key({'smartphone_brand': 'Apple'}, 'no') returned False
SUCCESS: find_key({'a': 'b', 0: 'd'}, 0) returned True
SUCCESS: find_key({}, 'anything') returned False

Congrats! All 4 test cases passed!

## Q3: find_key_and_value
----------------------------------------
SUCCESS: find_key_and_value({'smartphone_brand': 'Samsung', 'smartphone_model': 'S20'}, 'smartphone_brand') returned 'The value Samsung corresponds to the key smartphone_brand'
SUCCESS: find_key_and_value({'a': 'b', 'c': 'd'}, 'a') returned 'The value b corresponds to the key a'
SUCCESS: find_key_and_value({'p': 'q', 'r': 's'}, 'r') returned 'The value s corresponds to the key r'
SUCCESS: find_key_and_value({'smartphone_brand': 'Samsung'}, 'smartphone_color') returned 'Key smartphone_color not found in dictionary'
SUCCESS: find_key_and_value({}, 'anything') returned 'Key anything not found in dictionary'

Congrats! All 5 test cases passed!

## Q4: add_to_dict
----------------------------------------
SUCCESS: add_to_dict({'l': 'm', 'n': 'o', 'p': 'q'}, 'p', 'q') returned {'l': 'm', 'n': 'o', 'p': 'q'}
SUCCESS: add_to_dict({'a': 'b', 'c': 'd', 'p': 'q'}, 'p', 'q') returned {'a': 'b', 'c': 'd', 'p': 'q'}
SUCCESS: add_to_dict({9: 'b', 'c': 'd', 66: 'q'}, 66, 'q') returned {9: 'b', 'c': 'd', 66: 'q'}

Congrats! All 3 test cases passed!

## Q5: create_nested_dictionary
----------------------------------------
SUCCESS: create_nested_dictionary('DEN', 'wins', 28, 'losses', 2) returned {'DEN': {'wins': 28, 'losses': 2}}
SUCCESS: create_nested_dictionary('INST126', 'name', 'Joel', 'size', 100) returned {'INST126': {'name': 'Joel', 'size': 100}}
SUCCESS: create_nested_dictionary(1, 'a', 'b', 'c', 'd') returned {1: {'a': 'b', 'c': 'd'}}
SUCCESS: create_nested_dictionary('MIN', 'wins', 15, 'losses', 16) returned {'MIN': {'wins': 15, 'losses': 16}}

Congrats! All 4 test cases passed!

## Q6: find_nested_value
----------------------------------------
SUCCESS: find_nested_value(..., 'DEN', 'wins') returned 28
SUCCESS: find_nested_value(..., 'DEN', 'losses') returned 2
SUCCESS: find_nested_value(..., 'MIN', 'wins') returned 15
SUCCESS: find_nested_value(..., 'OKC', 'losses') returned 1
SUCCESS: find_nested_value(..., 'PHX', 'wins') returned 'Key PHX not found in dictionary'
SUCCESS: find_nested_value(..., 'anything', 'wins') returned 'Key anything not found in dictionary'
SUCCESS: find_nested_value(..., 'DEN', 'ties') returned 'Key ties not found in DEN'
SUCCESS: find_nested_value(..., 'MIN', 'win_pct') returned 'Key win_pct not found in MIN'

Congrats! All 8 test cases passed!

## Q7: update_nested_value
----------------------------------------
SUCCESS: update_nested_value(..., 'DEN', 'wins', 29) returned {'DEN': {'wins': 29, 'losses': 2}, 'MIN': {'wins': 15, 'losses': 16}}
SUCCESS: update_nested_value(..., 'DEN', 'losses', 3) returned {'DEN': {'wins': 28, 'losses': 3}}
SUCCESS: update_nested_value(..., 'DEN', 'ties', 0) returned {'DEN': {'wins': 28, 'losses': 2, 'ties': 0}}
SUCCESS: update_nested_value(..., 'PHX', 'wins', 5) returned 'Key PHX not found in dictionary'
SUCCESS: update_nested_value(..., 'anything', 'key', 1) returned 'Key anything not found in dictionary'

Congrats! All 5 test cases passed!

## Q8: update_dict_count
----------------------------------------
SUCCESS: update_dict_count({'apple': 1}, 'apple') returned {'apple': 1}
SUCCESS: update_dict_count({'apple': 5, 'orange': 1}, 'orange') returned {'apple': 5, 'orange': 1}
SUCCESS: update_dict_count({'DEN': 28, 'MIN': 15, 'PHX': 1}, 'PHX') returned {'DEN': 28, 'MIN': 15, 'PHX': 1}
SUCCESS: update_dict_count({'apple': 2}, 'apple') returned {'apple': 2}
SUCCESS: update_dict_count({'apple': 5, 'banana': 4}, 'banana') returned {'apple': 5, 'banana': 4}
SUCCESS: update_dict_count({'DEN': 29}, 'DEN') returned {'DEN': 29}

Congrats! All 6 test cases passed!

## BONUS Q9: update_dict_list
----------------------------------------
ERROR: update_dict_list({}, 'team_DEN', 100) - Expected {'team_DEN': [100]}, got {}
ERROR: update_dict_list({'team_DEN': [50]}, 'team_MIN', 25) - Expected {'team_DEN': [50], 'team_MIN': [25]}, got {'team_DEN': [50]}
SUCCESS: update_dict_list({'team_DEN': [50, 100]}, 'team_DEN', 100) returned {'team_DEN': [50, 100]}
SUCCESS: update_dict_list({'team_DEN': [50, 75, 100]}, 'team_DEN', 100) returned {'team_DEN': [50, 75, 100]}
SUCCESS: update_dict_list({'a': [1, 2, 3]}, 'a', 3) returned {'a': [1, 2, 3]}
ERROR: update_dict_list({'a': [1]}, 'b', 'hello') - Expected {'a': [1], 'b': ['hello']}, got {'a': [1]}

3 passed, 3 failed.
(If you see 'got None', the function may not be returning a value yet.)

## BONUS Q10: dict_from_lists
----------------------------------------
ERROR: dict_from_lists(['a', 'b'], ['c', 'd']) - Expected {'a': 'c', 'b': 'd'}, got None
ERROR: dict_from_lists([0, 'b'], ['c', 1]) - Expected {0: 'c', 'b': 1}, got None
ERROR: dict_from_lists([0, 6, 8, 10], [5, 1, 2, 3]) - Expected {0: 5, 6: 1, 8: 2, 10: 3}, got None

0 passed, 3 failed.
(If you see 'got None', the function may not be returning a value yet.)

## BONUS Q11: list_to_dict
----------------------------------------
ERROR: list_to_dict(['lunch,bread', 'breakfast,cereal', 'dinner,spaghetti'], ',') - Expected {'lunch': 'bread', 'breakfast': 'cereal', 'dinner': 'spaghetti'}, got None
ERROR: list_to_dict(['bread-$2.50', 'cereal-$1.25', 'spaghetti-$5.00'], '-') - Expected {'bread': '$2.50', 'cereal': '$1.25', 'spaghetti': '$5.00'}, got None
ERROR: list_to_dict(['INST126,undergraduate', 'INST326,undergraduate', 'INST802,graduate'], ',') - Expected {'INST126': 'undergraduate', 'INST326': 'undergraduate', 'INST802': 'graduate'}, got None

0 passed, 3 failed.
(If you see 'got None', the function may not be returning a value yet.)

========================================
## SUMMARY
Total: 42 passed, 9 failed (out of 51 tests)

9 test(s) need attention. Review the errors above and update your solution.py file.