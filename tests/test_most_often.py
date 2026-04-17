from lib.most_often import *

"""
If new item is added to the initial list
Returns new item appears in updated list
"""
def test_add_new_item_to_list():
    most_often = MostOften([30])
    most_often.add_new(31)
    assert most_often.starting_list == [30, 31]
    
#testing most often method 
#start with simple list [20,20]
#expect that get_most_often() -> 20

def test_get_most_often_on_basic_list():
    starting_list = [1,1]
    most_often = MostOften(starting_list)
    assert most_often.get_most_often() == 1

# [1,2,3]
# no clear winner becuase only one of each 

#[1,1,2,3]
# 1 would win due to multiple occurences 

# [ 30, 31, 28, 28, 29 ]
# ^ starting list
# [ 30, 31, 28, 29 ] 
# ^ unique 
#higest count = 2
# highest items [28]
# get_most_often() == 28

#testing get most often method for loop
#start with complex list [ 30, 31, 28, 28, 29 ]
#expect that get_most_often() -> 28

def test_get_most_often_on_complex_list():
    starting_list = [30, 31, 28, 28, 29]
    most_often = MostOften(starting_list)
    assert most_often.get_most_often() == 28

# testing now for no clear winner, when given complex list. 
def test_get_most_often_with_no_clear_winner():
    starting_list = [30,30,31,31]
    most_often = MostOften(starting_list)
    assert most_often.get_most_often() == 'no clear winner'

#testing most often method 
#start with simple list of strings ["a","a"]
#expect that get_most_often() -> "a"

def test_get_most_often_on_basic_list_of_strings():
    starting_list = ["a", "a"]
    most_often = MostOften(starting_list)
    assert most_often.get_most_often() == "a"

#testing get most often method for loop
#start with complex list of strings ["a","a", "b", "c"]
#expect that get_most_often() -> "a"

def test_get_most_often_on_complex_list_of_strings():
    starting_list = ["a","a", "b", "c"]
    most_often = MostOften(starting_list)
    assert most_often.get_most_often() == "a"

#testing for non idetical strings
# ["joe","Joe","JOE"] -> no clear winner 
def test_get_most_often_on_non_identical_strings():
    starting_list = ["joe","Joe","JOE"]
    most_often = MostOften(starting_list)
    assert most_often.get_most_often() == "no clear winner"
