from card_handler import build_deck

def main():
    deck = build_deck()
    for card in deck:
        print(card)
    print(len(deck))
main()
