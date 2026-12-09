from adafruit_circuitplayground.express import cpx
import time
import random

cpx.pixels.brightness = 0.1
cpx.pixels.fill((0, 0, 0))

score = 0
round_number = 1


def wait_for_press():
    while True:
        if cpx.button_a:
            while cpx.button_a:
                time.sleep(0.02)
                cpx.pixels.fill((255, 0, 0))
                time.sleep(0.02)
                cpx.pixels.fill((0, 0, 0))
            return "A"
        if cpx.button_b:
            while cpx.button_b:
                time.sleep(0.02)
                cpx.pixels.fill((0, 255, 0))
                time.sleep(0.02)
                cpx.pixels.fill((0, 0, 0))
            return "B"
        time.sleep(0.02)


def draw_card():
    return random.randint(1, 10)


def player_turn():
    total = 0
    print("Your total: 0")
    while True:
        print("Press A to HIT or B to STAY.")
        choice = wait_for_press()

        if choice == "A":
            card = draw_card()
            total += card
            print("You drew:", card, "| Your total:", total)
            if total == 21:
                print("You hit 21!")
                return total
            if total > 21:
                print("Bust! You went over 21.")
                return total
        else:
            print("You stay at", total)
            return total


def dealer_turn():
    total = 0
    print("Dealer's turn...")
    time.sleep(1)
    while total < 17:
        card = draw_card()
        total += card
        print("Dealer drew:", card, "| Dealer total:", total)
        time.sleep(1)
    return total


def play_round():
    global score

    print("")
    print("Your score:", score)

    player = player_turn()

    if player > 21:
        print("Result: You bust. Dealer wins.")
        print("Your total:", player)
        print("Score:", score)
        return

    if player == 21:
        print("Result: You reached 21! You win.")
        score += 2
        print("Your total:", player)
        print("Score:", score)
        return

    dealer = dealer_turn()

    if dealer > 21:
        print("Result: Dealer busts! You win!")
        score += 1
    elif player > dealer:
        print("Result: You win!")
        score += 1
    elif player == dealer:
        print("Result: Tie. No points.")
    else:
        print("Result: Dealer wins.")

    print("Your total:", player, "| Dealer total:", dealer)
    print("Score:", score)


while True:
    print("")
    print("ROUND", round_number, "")
    play_round()
    round_number += 1
    print("Press A or B to start the next round...")
    wait_for_press()