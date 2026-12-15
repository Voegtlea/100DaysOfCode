# making a black jack game, pretty sure i can bang this out without watching the videos first
# 
# first, make a deck of cards
#   i could use a two dimensional array
#   i could and probably will use a dictionary
# we havent gone over classes yet but i could make a card class that has two variables: suit and rank
# the key would be the numbers 1-52, 1 would be the ace of spades, 13 would be the king of spades, then repeat for hearts, clubs, diamonds
# forget making a new class
# step 1
# make a list, run it through a 2d for loop
# outer for loop, suit
# inner for loop, rank
# step 2
# pick two cards at random
# pop them off the deck
# put them in "hand" list
# 
# to do next, put the game play in a loop
#finish hand if statemnts
import random

def dealCards(deck):
    randValue = random.randint(0,len(deck))
    card = deck[randValue]
    del deck[randValue]
    return card


def generateDeck(deck):
    for i in range(1,14):
        if i == 1:
            deck.append(11)
            deck.append(11)
            deck.append(11)
            deck.append(11)
        elif i <= 10:
            deck.append(i)
            deck.append(i)
            deck.append(i)
            deck.append(i)
        elif i <= 13:
            deck.append(10)
            deck.append(10)
            deck.append(10)
            deck.append(10)

deck = []

playerHand = []
dealerHand = []

gameEndFlag = False

generateDeck(deck)

print(deck)

playerHand.append(dealCards(deck))
dealerHand.append(dealCards(deck))

playerHand.append(dealCards(deck))
dealerHand.append(dealCards(deck))

playerTotal = playerHand[0] + playerHand[1]
dealerTotal = dealerHand[0] + dealerHand[1]

print(deck)

print(f"you have a {playerHand[0]} and a {playerHand[1]} for a total of {playerTotal}")
print(f"The dealer is showing a {dealerHand[0]}")
print(f"The dealer actually has a {dealerHand[0]} and a {dealerHand[1]} for a total of {dealerTotal}")

nextPlay = input(f"Do you want to 'a' stand, 'b' hit, 'c' split or 'd' run away screaming.")

if nextPlay =='a':
    print(f"you have a {playerHand[0]} and a {playerHand[1]} for a total of {playerTotal}")
    print(f"The dealer has a {dealerHand[0]} and a {dealerHand[1]} for a total of {dealerTotal}")

    if dealerHand > playerHand:
        print("sorry you lost")
    elif dealerHand < playerHand:
        print("you win")
    elif playerHand == dealerHand:
        print("the game is a tie")
    else:
        print("something went wrong")
        gameEndFlag == True
elif nextPlay == 'b':
    print("TODO 2nd")
elif nextPlay == 'c':
    print("TODO 3rd")
elif nextPlay == 'd':
    print("TODO 1st")
else:
    print(f"{nextPlay} is not an option")
    print("TODO 0nrd make this option loop the next play selection until the player selects a proper selection")