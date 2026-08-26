from blackjack import Blackjack
from card_handler import Cards

def main():
    blackjack = Blackjack()
    deck = Cards(blackjack.total_decks)
    deck.shuffle_deck()

    print()
    for i in range(0, 3):
        blackjack.hand.append(blackjack.draw(deck.deck))
        print(blackjack.hand)
        blackjack.check_total()
        print()

main()
