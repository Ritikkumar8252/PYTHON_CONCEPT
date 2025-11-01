"""
🎮 ROCK PAPER SCISSORS GAME - WITH SCORE TRACKING

🧠 Game Logic:
- User chooses Rock, Paper, or Scissors.
- Computer randomly chooses the same.
- Game decides the winner based on standard rules:
    Rock beats Scissors,
    Scissors beats Paper,
    Paper beats Rock.

🔁 Loop allows repeated play with score tracking.
"""


import random

print("WELCOME TO ROCK PAPER SCISSORS GAME\n")
count_win = 0
count_lose = 0
count_draw = 0
while True:
    user_choose = input("Choose from the options [ROCK, PAPER, SCISSORS]: ")
    user_choose = user_choose.upper()

    if user_choose in ["ROCK", "PAPER", "SCISSORS"]:
        computer_choose = random.choice(["ROCK", "PAPER", "SCISSORS"])
        print(f"Computer chooses: {computer_choose}")

        if user_choose == computer_choose:
            print("Match Draw")
            count_draw +=1

        elif (computer_choose == "ROCK" and user_choose == "SCISSORS") or \
             (computer_choose == "PAPER" and user_choose == "ROCK") or \
             (computer_choose == "SCISSORS" and user_choose == "PAPER"):
            print("Computer Wins")
            count_lose +=1

        else:
            print("User Wins")
            count_win +=1
    else:
        print("Please enter a valid input.")
        continue

    # Ask if the user wants to play again
    while True:
        play_again = input("Do you want to play again? (yes/no): ").lower()
        if play_again == "yes":
            input("Press Enter key to continue...")
            break  # break inner loop, continue outer loop
        elif play_again == "no":
            print("\nThanks for playing!")
            print(f"🏆 You won {count_win} times, lost {count_lose} times, and draw {count_draw} times.")
            exit()
        else:
            print("Please enter 'yes' or 'no' only.") 
