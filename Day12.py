# Notes on scope
# a variable declared in a function is only accessable in that function
# a variable declared outside of a function is global and can be referenced inside of a function
# variables and code outside of a function are considered 'top level'
# there is no block scope in python
# you can only reassign a variable in the scope it was declared, unless you use the global or nonlocal keywords
# you can read global variables in local functions but not change them. 
# you cannot read or change local variables out side of their scope
# to modify global variables in local scope type 'global variableName'
# recomendation is to not change global variables in local scope
# golbal variables are usually considerd constants, are typed in uppercase, and are never changed

# potato = 2

# def print_potato():
#     #print(potato)
#     potato = 4
#     print(potato)

# print_potato()
# print(potato)

# def prime_number_checker(num):
#     prime_number = False
#     if num == 2:
#         prime_number = True
#     else:
#         for i in range(2,num):
#             print(i)
#             if i == num:
#                 print("stopped here 1:")
#                 return True
#             elif num % i == 0:
#                 print("stopped here 2:")
#                 return False
#             elif num % i != 0:
#                 print("stopped here 3:")
#                 prime_number = True

#     return prime_number
        

# print(prime_number_checker(2))


# potato = 2

# def print_potato():
#     global potato
#     print(potato)
#     potato = 4
#     print(potato)

# print_potato()
# print(potato)

import random

EASY_TURN_COUNT = 10
HARD_TURN_COUNT = 5
MAX_VALUE = 100
MIN_VALUE = 1

def welcome():
    number_of_turns = 0
    print("Welcome to the game")
    while number_of_turns == 0:
        difficulty = input("select difficulty: type 'e' for easy (10 turns), or 'h' for hard (5 turns)")
        if difficulty == 'e':
            number_of_turns = EASY_TURN_COUNT
        elif difficulty == 'h':
            number_of_turns = HARD_TURN_COUNT
        else:
            print(f"{difficulty} is not a valid choice")
    play_game(number_of_turns)

def play_game(turns):
    num_turns = turns
    print(f"I'm thinking of a number between {MIN_VALUE} and {MAX_VALUE}:")
    goal_number = random.randint(MIN_VALUE,MAX_VALUE)
    game_won = False

    while num_turns > 0:
        print(f"you have {num_turns} turns left:")
        number_choice = int(input("make a guess: "))
        platnum = number_comparator(number_choice, goal_number)
        if platnum == True:
            num_turns = 0
            game_won = True
        else:
            num_turns = num_turns -1
       
    return game_won
            

def number_comparator(value, target):
    target_reached = False
    print(value)
    print(target)
    if value < target:
        print("too low")
    elif target < value:
        print("too high")
    elif target == value:
        print("nailed it")
        target_reached = True
    return target_reached

flag_loop = False
while flag_loop == False:
    welcome()
    play_again = input("would you like to play again? Press 'y' for yes press 'n' for no")
    if play_again == 'y':
        flag_loop = False
    elif play_again == 'n':
        flag_loop = True
    else:
        print(f"{play_again} is not a valid option")