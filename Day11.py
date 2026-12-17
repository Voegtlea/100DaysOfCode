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
    randValue = random.randint(0,len(deck) - 1)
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

def handTotals(Hand):
    cardValue = 0
    for i in Hand:
        cardValue = cardValue + i
    return cardValue

def showHand(Hand):
    for i in Hand:               
        print(i)
     
deck = []

playerHand = []
dealerHand = []

gameEndFlag = False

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
        print(f"you have")
        showHand(playerHand)
        print(f"For a total of {handTotals(playerHand)}")
        print(f"The dealer is showing a {dealerHand[0]}")
        nextPlay = input(f"Do you want to 'a' stand, 'b' hit, or 'd' run away screaming.")

        if nextPlay =='a':

            dealerTotal = handTotals(dealerHand)
            while dealerTotal < 17:
                dealerHand.append(dealCards(deck))
                dealerTotal = handTotals(dealerHand)

            print("Your have: ")
            showHand(playerHand)            
            playerTotal = handTotals(playerHand)
            print(f"For a total of: {playerTotal}")

            print("The dealer has:")
            showHand(dealerHand)
            dealerTotal = handTotals(dealerHand)
            print(f"For a total of: {dealerTotal}")

            if dealerTotal > 21 and playerTotal <= 21:
                print("Dealer busts, You win.")
            elif dealerTotal <= 21 and playerTotal > 21:
                print("You bust, dealer wins.")
            elif dealerTotal > 21 and playerTotal > 21:
                print("both bust, it's a tie")
            elif dealerTotal > playerTotal:
                print("dealer wins")
            elif dealerTotal < playerTotal:
                print("you win")
            elif playerTotal == dealerTotal:
                print("the game is a tie")
            else:
                print("something went wrong")
                gameEndFlag = True
                nextPlayFlag = True            
           
            anotherHandFlag = False
            while anotherHandFlag == False:
                gameEnd = input("to play again press 'y', to end the game press 'n'")
                if gameEnd == 'y':
                    anotherHandFlag = True
                    nextPlayFlag = True
                    dealerHand.clear()
                    playerHand.clear()
                    deck.clear()
                elif gameEnd == 'n':
                    anotherHandFlag = True
                    nextPlayFlag = True
                    gameEndFlag = True
                else:
                    print("that is not a valid choice")

            
        elif nextPlay == 'b':
            playerHand.append(dealCards(deck))
        elif nextPlay == 'd':
            nextPlayFlag = True
            gameEndFlag = True
        else:
            print(f"{nextPlay} is not an option")
            