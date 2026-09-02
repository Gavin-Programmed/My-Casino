from card_handler import Games, Cards

class Blackjack(Games):
    def __init__(self):
        super().__init__(6)
        self.hand_count = 0
        self.__Ace__ = False
        self.__Split__ = False

    def count_card(self, card):
        letter = card[0]
        if letter == 'J':
            self.hand_count += 10
        elif letter == 'Q':
            self.hand_count += 10
        elif letter == 'K':
            self.hand_count += 10
        elif letter == 'A':
            if self.hand_count > 10:
                self.hand_count += 1
            else:
                self.hand_count += 11
                self.__Ace__ = True
        elif int(letter) == 1:
            if int(card[1]) == 0:
                self.hand_count += 10
        else:
            self.hand_count += int(letter)
        if self.hand_count > 21:
            if self.__Ace__ == True:
                self.hand_count -= 10
                self.__Ace__ = False

    def draw(self, deck):
        card = super().draw(deck)
        self.count_card(card)
        self.hand.append(card)

    def split(self, hands):
        for i in range(0, len(hands)):
            if hands[i] == self:
                new_hand = Blackjack()
                new_hand.__Split__ = True
                hands[i].__Split__ = True
                new_hand.hand.append(hands[i].hand.pop())
                hands.insert(i + 1, new_hand)

    def check_total(self):
        if len(self.hand) < 2:
            print(self.hand_count)
        elif len(self.hand) == 2:
            if self.hand_count == 21:
                print("Blackjack")
            else:
                print(self.hand_count)
        else:
            if self.hand_count > 21:
                print("Bust")
            else:
                print(self.hand_count)