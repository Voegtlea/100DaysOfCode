import random
import Day4Module
#random numbers
"""random_integer = random.randint(1,10)
print(random_integer)

new_number = random_integer + Day4Module.my_favorite_number

print(new_number)

reandom_float = random.uniform(1, 10)

print(reandom_float)

coin_flip_int = random.randint(1,25)
coin_flip = coin_flip_int % 2

if coin_flip !=0:
    print("heads")
else:
    print("tails")
"""

player_input = int(input("Pick 1 for rock, 2 for paper, 3 for scisors"))
print(player_input)

computer_input = random.randint(1,3)
print(computer_input)

if(player_input == computer_input):
    print("It's a tie")
elif(player_input == 1 and computer_input == 3 or
     player_input == 2 and computer_input == 1 or
     player_input == 3 and computer_input == 2):
    print("player wins")
elif(player_input == 1 and computer_input == 2 or
     player_input == 2 and computer_input == 3 or
     player_input == 3 and computer_input == 1):
    print("computer wins")
else:
    print("you made a bad choice")