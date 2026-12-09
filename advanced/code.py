from adafruit_circuitplayground.express import cpx
import time
import random

cpx.pixels.brightness = 0.3
cpx.pixels.fill((0, 0, 0))

score = 0
round_number = 1


def new_deck():
    deck = []
    for i in range(4):
        for card in ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]:
            deck.append(card)
    return deck


def draw(deck):
    if len(deck) == 0:
        print("Error: Deck is empty.")
        return None
    card = random.choice(deck)
    deck.remove(card)
    return card


def total(cards):
    total = 0
    aces = 0
    for card in cards:
        if card == "A":
            total += 11
            aces += 1
        elif card == "J" or card == "Q" or card == "K":
            total += 10
        elif card.isdigit():
            total += int(card)
        else:
            print("Unknown card:", card)
            return 0
    while total > 21 and aces > 0:
        total -= 10
        aces -= 1
    return total


def wait_for_press():
    while True:
        if cpx.button_a:
            while cpx.button_a:
                time.sleep(0.02)
                cpx.pixels.fill((255, 255, 0))
                time.sleep(0.05)
                cpx.pixels.fill((0, 0, 0))
            return "A"
        if cpx.button_b:
            while cpx.button_b:
                time.sleep(0.02)
                cpx.pixels.fill((0, 0, 255))
                time.sleep(0.05)
                cpx.pixels.fill((0, 0, 0))
            return "B"
        time.sleep(0.02)


def player_turn(deck):
    cards = []
    while True:
        print("Press A to HIT or B to STAY.")
        choice = wait_for_press()
        if choice == "A":
            card = draw(deck)
            if card is None:
                return cards
            cards.append(card)
            print("You drew:", card, "| Your total:", total(cards))
            if total(cards) == 21:
                return cards
            if total(cards) > 21:
                return cards
        else:
            return cards


def dealer_turn(deck):
    cards = []
    while total(cards) < 17:
        card = draw(deck)
        if card is None:
            return cards
        cards.append(card)
        print("Dealer drew:", card, "| Dealer total:", total(cards))
        time.sleep(1)
    return cards


def play_round():
    global score
    deck = new_deck()

    print("")
    print("Your score:", score)

    player_cards = player_turn(deck)
    player = total(player_cards)

    if player > 21:
        print("Result: You bust. Dealer wins.")
        cpx.pixels.fill((255, 0, 0))
    elif player == 21:
        print("Result: You reached 21! You win.")
        cpx.pixels.fill((0, 255, 0))
        score += 2
    else:
        dealer_cards = dealer_turn(deck)
        dealer = total(dealer_cards)

        if dealer > 21:
            print("Result: Dealer busts! You win.")
            cpx.pixels.fill((0, 255, 0))
            score += 1
        elif player > dealer:
            print("Result: You win!")
            cpx.pixels.fill((0, 255, 0))
            score += 1
        elif player == dealer:
            print("Result: Tie. No points.")
            cpx.pixels.fill((255, 165, 0))
        else:
            print("Result: Dealer wins.")
            cpx.pixels.fill((255, 0, 0))

        print("Your total:", player, "| Dealer total:", dealer)

    print("Score:", score)


while True:
    print("")
    print("ROUND", round_number, "")
    play_round()
    round_number += 1
    print("Press A or B to start the next round...")
    wait_for_press()