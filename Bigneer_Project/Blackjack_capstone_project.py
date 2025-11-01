import random

print("....WELCOME TO BLACK JACK CAPSTONE GAME....")

# Define card values
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]  # 11 is Ace, face cards = 10

# Initial card draw
user_cards = random.choices(cards, k=2)
computer_cards = random.choices(cards, k=2)

# Adjust user's initial Ace values if needed
while sum(user_cards) > 21 and 11 in user_cards:
    user_cards[user_cards.index(11)] = 1
user_score = sum(user_cards)
print(f"Your cards: {user_cards}, current score: {user_score}")

# -------------------- USER TURN --------------------
while True:
    choice = input("Type 'play' to get another card, type 'stop' to pass: ").lower()

    if choice == "play":
        user_cards.append(random.choice(cards))
        user_score = sum(user_cards)

        # Adjust Aces
        while user_score > 21 and 11 in user_cards:
            user_cards[user_cards.index(11)] = 1
            user_score = sum(user_cards)

        print(f"Your cards: {user_cards}, current score: {user_score}")

        if user_score > 21:
            print("You went over 21. You lose! Computer wins.")
            exit()

    elif choice == "stop":
        print(f"Your final score: {user_score}")
        break

    else:
        print("Invalid input. Please type 'play' or 'stop'.")

# -------------------- COMPUTER TURN --------------------
# Adjust Aces in initial hand
while sum(computer_cards) > 21 and 11 in computer_cards:
    computer_cards[computer_cards.index(11)] = 1
computer_score = sum(computer_cards)

# Computer draws until 17 or more
while computer_score < 17:
    computer_cards.append(random.choice(cards))
    while sum(computer_cards) > 21 and 11 in computer_cards:
        computer_cards[computer_cards.index(11)] = 1
    computer_score = sum(computer_cards)

print(f"Computer's final hand: {computer_cards}, final score: {computer_score}")

# -------------------- FINAL RESULT --------------------
if computer_score > 21:
    print("Computer went over 21. You win!")
elif user_score > computer_score:
    print("You win!")
elif user_score < computer_score:
    print("Computer wins!")
else:
    print("It's a draw!")


