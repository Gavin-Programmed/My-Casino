from constants import SUITS, RANKS

def build_deck(max_decks: int = 1) -> list:
    decks = 0
    deck = []
    while max_decks > decks:
        decks += 1
        for suit in SUITS:
            for rank in RANKS:
                deck.append(f"{rank}-{suit}")
    return deck
