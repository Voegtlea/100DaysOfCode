"""#if else shiz
print("welcome to rolecoster ")
height = int(input("What is your height"))

if height == 120:
    print("ugh")
else:
    print("big ugh")

number = int(input("enter a number"))

if number%2 != 0:
    print("number is odd")
else:
    print("number is even")


print("WELCOME TO PIZZA")
size = input("WHAT ZIZE DO YOU WANT: s, m, OR L, OR XL")

cost = 0
if size == "s":
    print("small pizza comin up")
    cost = 2
elif(size == "m"):
    print("this better be for two people")
    cost = 4
elif(size == "L"):
    print("lard ass")
    cost = 6
else:
    print("you gettin a large")
    cost = 6

pep = input("you want PEPPERONI? y or n ")
chese = input("extra cheese? y or n")
if pep == "y":
    print("peperons")
    cost += 2

if chese == "y":
    print("extra cheese is 2 dollas")
    cost += 2

print(f"Yous owe me {cost} dollars")
"""
# logical operators 
# A and B
# C or D
# not E

#for strings using \ will act as an escape, meaning it will ignore the symbol and print it like a string, IE. "tom said \" eat pie\", and we did"
#   will print out tom said "eat pie", and we did instead of throwing an error for the extra quotation marks
# using .lower will turn your string into all lowercase.

print("you are in a shitty dungeon.")
direction = input("Do you go left (type \"l\"), right (type \"r\"), foward (type \"f\"), or back (type \"b\")").lower()
if direction == "l":
    print("You walk down the left path and come to another fork.")
    direction = input("choose a new direction (l, r, f, b)")
    if direction == "l":
        print("A psychotic duck appears and chases you out of the Dungeon.")
    elif direction == "r":
        print("You fall into a pit and die")
    elif direction == "f":
        print("You walk down the foward path and come to another fork.")
        direction = input("choose a new direction (l, r, f, b)")
        if direction == "l":
            print("A gost and a duck are playing poker. You join in their game.")
            print("They cheat and you lose all your money. You now have to work it off by cleaning the dungeon.")
        elif direction == "r":
            print("While walking down the right path you wipe a cobweb out of your face.")
            print("That was a load bearing cobweb.")
            print("The entire dungeon collapese around you. The ghost and duck are quite mad.")
        elif direction == "f":
            print("You walk down the foward path and come to the treasure room. You win.")
        elif direction == "b":
            print("You leave the dungeon, you are safe")
        elif(direction == "light"):
            print("you can see the way to the treasure, you follow the path, you are rich now.")
        else:
            print("That wasn't an option, you die")
    elif direction == "b":
        print("You leave the dungeon, you are safe")
    elif(direction == "light"):
        print("you can see the way to the treasure, you follow the path, you are rich now.")
    else:
        print("That wasn't an option, you die")
elif direction == "r":
    print("You fall into a pit and die")
elif direction == "f":
    print("A ghost appears and has you arrested for tresspassing")
elif direction == "b":
    print("You leave the dungeon, you are safe")
elif(direction == "light"):
    print("you can see the way to the treasure, you follow the path, you are rich now.")
else:
    print("That wasn't an option, you die")

print("Game Over")