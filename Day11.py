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
# need to bust right as soon as goes over 21
# neen to make aces work correctly

# some problems Claude pointed out
#   I dont asses the hand for a pair of aces on the first deal
#   after switching an ace from 11 to 1 i dont check for a bust
#   I dont allow for finding blackjack

# random note 'tracemalloc' is a debug tool to trace memory blocks allocated by python, good for checking memory leaks

#random note 'assert' for debugging, is a built-in debugging statement that tests whether a condition is true, 
# halting the program with an AssertionError if the condition evaluates to false. IE: assert price> 0, "price must be positive"
# if price is 0 or negative then "price must be positive" is printed out

#look up python unittest. for unit testing

"""
I'm going to leave claudes notes here cuz i need to move on with the course

Here are the likely bugs, most serious first, with line numbers into Day11.py. I haven't changed anything.

1. Ace conversion only fixes one ace, and nothing re-checks the total

Player, lines 158-164: when a hit takes the hand over 21, one 11 becomes a 1 and playerBustFlag is set to False straight away. It's never checked whether the hand is still over 21. For example, 11 + 11 + 10 totals 32, and after one conversion it's 22. The flag says "no bust," so the player can stand on 22.
Dealer, lines 144-151: the same pattern. After one ace is converted, the dealer's total can still be over 21. The loop condition dealerTotal < 17 is false, so the loop exits with dealerBustFlag still False. Then calculateFinalHand compares totals, so a dealer on 22 can "beat" a player on 20.
The fix, in words: convert aces one at a time until the hand is no longer over 21, or no aces are left. Only then decide whether it's a bust.

2. Two aces on the initial deal
Two 11s total 22, but the first bust check only happens after a hit (lines 117-124). The player sees "a total of 22" and can stand. A dealer with two aces has the same problem. The dealer's loop is skipped because 22 is not under 17, and the hand is never marked as a bust.

3. No natural blackjack check
A starting hand of 21 isn't detected for either side. The player is still asked to hit or stand, and could hit on 21. The dealer's two-card 21 isn't looked at before the player plays. You already have a note about aces and busting in your comments at the top (lines 20-21), so you may be aware of some of this.

4. A function depends on a global variable
showHandBeforeDealer(Hand) reads dealerHand directly (line 75) instead of receiving it as a parameter. It works now because the global exists, but it breaks if you rename or move that variable. It's also why that function can't be tested on its own.

5. Smaller issues

Unused variables: playerTotal and dealerTotal are set at lines 123-124 and never used before being recalculated.
Redundant branch: elif i <= 13 in generateDeck (line 39) is always true at that point, so else would do.
Input handling: 'A' or 'a ' is treated as invalid. Calling .strip().lower() on the input would accept them.
Prompt spacing: the prompts have no trailing space, so your text runs into whatever the user types.
Quitting: choosing 'd' ends the game with no message.

Bugs 1 and 2 are the ones that give wrong results. If you want, I can describe how I'd restructure the ace handling in prose, or show it in code. I won't write any unless you ask."""


import random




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

def dealCards(deck):
    randValue = random.randint(0,len(deck) - 1)
    card = deck[randValue]
    del deck[randValue]
    return card

def bustCheck(Hand):
    #print(f"handtotals: {handTotals(Hand)}")
    if handTotals(Hand) > 21:
        return True
    else:
        return False

def aceCheck(Hand):
    for i in Hand:
        if i == 11:
            return True
    return False

def handTotals(Hand):
    cardValue = 0
    for i in Hand:
        cardValue = cardValue + i
    return cardValue

def showHandBeforeDealer(Hand):
    print(f"you have")
    for i in Hand:               
        print(i)
    print(f"For a total of {handTotals(Hand)}")
    print(f"The dealer is showing a {dealerHand[0]}")

def showHandAfterDealer(HandPlayer, HandDealer):
    print(f"you have")
    for i in HandPlayer:               
        print(i)
    print(f"For a total of {handTotals(HandPlayer)}")

    print(f"The dealer has: ")
    for i in HandDealer:               
        print(i)
    print(f"For a total of {handTotals(HandDealer)}")

def calculateFinalHand(HandPlayer, HandDealer, FlagPlayer, FlagDealer):

    showHandAfterDealer(HandPlayer, HandDealer)
    if FlagPlayer == True:
        print("You bust, dealer Wins")
    elif FlagDealer == True:
        print("Dealer Busts, You win")
    elif handTotals(HandPlayer) > handTotals(HandDealer):
        print("You win")
    elif handTotals(HandPlayer) < handTotals(HandDealer):
        print("Dealer wins")
    elif handTotals(HandPlayer) == handTotals(HandDealer):
        print("it is a tie")


deck = []

playerHand = []
dealerHand = []

gameEndFlag = False
playerBustFlag = False
dealerBustFlag = False

while gameEndFlag == False:
    generateDeck(deck)

    #print(deck)

    playerHand.append(dealCards(deck))
    dealerHand.append(dealCards(deck))

    playerHand.append(dealCards(deck))
    dealerHand.append(dealCards(deck))

    playerTotal = handTotals(playerHand)
    dealerTotal = handTotals(dealerHand)

    #print(deck)

    
    #print(f"The dealer actually has a {dealerHand[0]} and a {dealerHand[1]} for a total of {dealerTotal}")
    
    nextPlayFlag = False

    while nextPlayFlag == False:
        
        showHandBeforeDealer(playerHand)
        
        nextPlay = input(f"Do you want to 'a' stand, 'b' hit, or 'd' run away screaming.")

        if nextPlay =='a':

            dealerTotal = handTotals(dealerHand)
            while dealerTotal < 17 and dealerBustFlag != True:
                dealerHand.append(dealCards(deck))
                dealerBustFlag = bustCheck(dealerHand)
                if dealerBustFlag == True and aceCheck(dealerHand) == True:
                    for i in range(0,len(dealerHand)):
                        if dealerHand[i] == 11:
                            dealerHand[i] = 1
                            dealerBustFlag = False
                            break
                dealerTotal = handTotals(dealerHand)
            
            calculateFinalHand(playerHand, dealerHand, playerBustFlag, dealerBustFlag)
            nextPlayFlag = True            

        elif nextPlay == 'b':
            playerHand.append(dealCards(deck))
            playerBustFlag = bustCheck(playerHand)
            if playerBustFlag == True and aceCheck(playerHand) == True:
                for i in range(0,len(playerHand)):
                    if playerHand[i] == 11:
                        playerHand[i] = 1
                        playerBustFlag = False
                        break
            elif playerBustFlag == True:
                calculateFinalHand(playerHand, dealerHand, playerBustFlag, dealerBustFlag)
                nextPlayFlag = True

        elif nextPlay == 'd':
            nextPlayFlag = True
            gameEndFlag = True
        else:
            print(f"{nextPlay} is not an option")

    anotherHandFlag = False
    while anotherHandFlag == False and gameEndFlag == False:
        gameEnd = input("to play again press 'y', to end the game press 'n'")
        if gameEnd == 'y':
            anotherHandFlag = True
            dealerBustFlag = False
            playerBustFlag = False
            dealerHand.clear()
            playerHand.clear()
            deck.clear()
        elif gameEnd == 'n':
            anotherHandFlag = True
            gameEndFlag = True
        else:
            print("that is not a valid choice")
            