
# Claude's version of the deck function, kept separate from Day11.py for comparison.
import random

RANKS = [2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10, 11]  # 2-10, then J/Q/K as 10s, then Ace as 11


def generate_deck():
    """Fill the deck list with 52 cards: the 13 ranks repeated once per suit (4 times)."""
    deck = []
    for _ in range(4):
        deck.extend(RANKS)
    return deck


def deal_card(deck, hand):
    """Move the top card of the deck into the given hand."""
    hand.append(deck.pop())


def initial_deal(deck, player_hand, dealer_hand):
    """Deal two cards each, alternating player, dealer, player, dealer."""
    for _ in range(2):
        deal_card(deck, player_hand)
        deal_card(deck, dealer_hand)


card_deck = generate_deck()
random.shuffle(card_deck)

#print(card_deck)

playerHand = []
dealerHand = []
initial_deal(card_deck, playerHand, dealerHand)

print(f"Player: {playerHand}")
print(f"Dealer: {dealerHand}")
print(f"Cards left in deck: {len(card_deck)}")