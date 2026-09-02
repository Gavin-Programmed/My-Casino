from blackjack import Blackjack
from card_handler import Cards

def build_player_hands(players = int(), deck_obj = object()) -> list:
    hands = list()
    
    for i in range(0, players + 1):
        hand = Blackjack()
        hand.draw(deck_obj.deck)
        hands.append(hand)
    for i in range(0, players + 1):
        hands[i].draw(deck_obj.deck)

    return hands

def main():
    blackjack = Blackjack()
    deck = Cards(blackjack.total_decks)
    deck.shuffle_deck()

    player_hands = build_player_hands(3, deck)
    dealer = player_hands.pop()


    player_hands[0].split(player_hands)


    for current in player_hands:
        print(current.hand)

    print()
    print(dealer.hand)

    #print()
    #for i in range(0, 3):
    #    blackjack.hand.append(blackjack.draw(deck.deck))
    #    print(blackjack.hand)
    #    blackjack.check_total()
    #    print()

main()