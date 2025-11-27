import random
from art import logo
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
game_begin = input("Welcome to the black jack game! 'yes' to play and 'no' to exit").lower()
if game_begin == "yes":
    print(logo)
else:
    print("Goodbye!")
    raise SystemExit

# --- minimal helper: adjust ace values (11 -> 1) while total > 21 ---
def adjust_for_aces(hand):
    total = sum(hand)
    # convert one 11 to 1 repeatedly while total > 21 and there is an ace
    while total > 21 and 11 in hand:
        hand[hand.index(11)] = 1
        total = sum(hand)
    return total

user_cards = random.sample(cards, 2)
print(f"The user cards are {user_cards}")

# check blackjack BEFORE adjusting aces (blackjack = 21 with exactly 2 cards, ace counts as 11)
user_has_blackjack = (len(user_cards) == 2 and sum(user_cards) == 21)

# now adjust aces for totals used in gameplay
user_card_total = adjust_for_aces(user_cards)
print(f" The user card total is = {user_card_total}")

computer_cards = random.sample(cards, 2)
print(f"Computer cards {computer_cards[0]}")

# check computer blackjack BEFORE adjusting aces
computer_has_blackjack = (len(computer_cards) == 2 and sum(computer_cards) == 21)

computer_cards_total = adjust_for_aces(computer_cards)
print(f"total of computer cards = {computer_cards_total}")

# --- handle blackjack cases correctly ---
if user_has_blackjack or computer_has_blackjack:
    if user_has_blackjack and computer_has_blackjack:
        print("Both have Blackjack! It's a draw.")
    elif user_has_blackjack:
        print(f"User won and the score is {sum(user_cards)}!, Blackjack!!")
    else:
        print("Computer won with Blackjack! User lost ;(")
    raise SystemExit

# --- check user bust (after ace-adjust) and stop immediately if busted ---
if user_card_total > 21:
    # try to adjust again (adjust_for_aces already ran, but keep this safe)
    user_card_total = adjust_for_aces(user_cards)
    if user_card_total > 21:
        print("User lost!")
        raise SystemExit

# --- allow one extra draw (keeps your original single-draw behaviour) ---
draw_another_card = input("Do you want to draw another card??? (yes/no) ").lower()
if draw_another_card == "yes":
    extra_card = random.sample(cards, 1)   # returns a list like [value]
    user_cards = user_cards + extra_card
    user_card_total = adjust_for_aces(user_cards)
    print(user_cards)
    print(f"User Total after new card is {user_card_total}")

    # if user busts after that draw, stop
    if user_card_total > 21:
        print("User lost!")
        raise SystemExit

# --- computer draws until 17, using ace-adjust each time ---
while computer_cards_total < 17:
    new_card = random.choice(cards)
    computer_cards.append(new_card)
    computer_cards_total = adjust_for_aces(computer_cards)

# --- final resolution ---
if computer_cards_total > 21:
    print(f"User won and the score is {user_card_total} and computer lost and the score is {computer_cards_total}!")
else:
    if computer_cards_total == user_card_total:
        print(f"It is draw as the computer score is {computer_cards_total} and the userscore is {user_card_total}")
    elif computer_cards_total > user_card_total:
        print(f"Computer won and the score is {computer_cards_total}!!")
    elif user_card_total > computer_cards_total:
        print(f"User won and the score is {user_card_total}!")
