from constants import SUITS, RANKS
import random

def build_deck(max_decks = int()) -> list:
    decks = 0
    deck = []
    while max_decks > decks:
        decks += 1
        for suit in SUITS:
            for rank in RANKS:
                deck.append(f"{rank}-{suit}")
    return deck

class Cards():
    def __init__(self, decks = int()):
        self.total_decks = decks
        self.create_deck()

    def create_deck(self):
        self.deck = build_deck(self.total_decks)

    def shuffle_deck(self):
        random.shuffle(self.deck)

class Games():
    def __init__(self, decks = int()):
        self.total_decks = decks
        self.hand = list()
        
    def draw(self, deck):
        output = deck[0]
        deck.pop(0)
        return output
