# This was created entirely by Claude for reference purposes
# Prompt: Create a black jack game in python that prints to the console.
"""Console Blackjack - step 1: cards, deck and hand scoring."""
import random

SUITS = ["♠", "♥", "♦", "♣"]
RANKS = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]


class Card:
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def value(self):
        """Base value; aces count 11 here and are lowered in Hand.total()."""
        if self.rank == "A":
            return 11
        if self.rank in ("J", "Q", "K"):
            return 10
        return int(self.rank)

    def __str__(self):
        return f"{self.rank}{self.suit}"


class Deck:
    def __init__(self):
        self.cards = [Card(r, s) for s in SUITS for r in RANKS]
        random.shuffle(self.cards)

    def deal(self):
        return self.cards.pop()


class Hand:
    def __init__(self):
        self.cards = []

    def add(self, card):
        self.cards.append(card)

    def total(self):
        total = sum(c.value() for c in self.cards)
        aces = sum(1 for c in self.cards if c.rank == "A")
        while total > 21 and aces:
            total -= 10
            aces -= 1
        return total

    def __str__(self):
        return " ".join(str(c) for c in self.cards)


def play_round():
    """Play one round. Returns 'win', 'lose' or 'push'."""
    deck = Deck()
    player, dealer = Hand(), Hand()
    for _ in range(2):
        player.add(deck.deal())
        dealer.add(deck.deal())

    print(f"\nDealer shows: {dealer.cards[0]} ??")

    # Natural blackjack: 21 on the first two cards
    if player.total() == 21 or dealer.total() == 21:
        print(f"Your hand:   {player} (total {player.total()})")
        print(f"Dealer hand: {dealer} (total {dealer.total()})")
        if player.total() == dealer.total():
            print("Both have blackjack!")
            return "push"
        if player.total() == 21:
            print("Blackjack! You win!")
            return "win"
        print("Dealer has blackjack.")
        return "lose"

    # Player's turn
    while True:
        print(f"Your hand: {player} (total {player.total()})")
        if player.total() >= 21:
            break
        choice = input("Hit or stand? [h/s]: ").strip().lower()
        if choice == "h":
            card = deck.deal()
            player.add(card)
            print(f"You drew {card}.")
        elif choice == "s":
            break
        else:
            print("Please enter 'h' or 's'.")

    if player.total() > 21:
        print("You bust!")
        return "lose"

    # Dealer's turn: draws until 17 or more
    print(f"\nDealer's hand: {dealer} (total {dealer.total()})")
    while dealer.total() < 17:
        card = deck.deal()
        dealer.add(card)
        print(f"Dealer draws {card}. Total {dealer.total()}")

    p, d = player.total(), dealer.total()
    if d > 21:
        print("Dealer busts!")
        return "win"
    if p > d:
        return "win"
    if p < d:
        return "lose"
    return "push"


MESSAGES = {
    "win": "You win this round!",
    "lose": "Dealer wins this round.",
    "push": "Push - it's a tie.",
}


def main():
    print("=" * 30)
    print("   WELCOME TO BLACKJACK")
    print("=" * 30)
    print("Get closer to 21 than the dealer without going over.")
    print("Dealer draws until 17.")

    score = {"win": 0, "lose": 0, "push": 0}
    try:
        while True:
            result = play_round()
            score[result] += 1
            print(f"\n>> {MESSAGES[result]}")
            print(f"Score - Wins: {score['win']}  Losses: {score['lose']}  Pushes: {score['push']}")
            again = input("\nPlay again? [y/n]: ").strip().lower()
            if again not in ("y", "yes"):
                break
    except (EOFError, KeyboardInterrupt):
        print()
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
