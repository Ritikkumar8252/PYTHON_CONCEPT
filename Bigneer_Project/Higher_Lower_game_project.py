# Higher or Lower Game
# 🎯 Goal: Guess the number chosen by the computer

import random  # To generate random number

def higher_lower_game():
    """
    A number guessing game where the user guesses a number between 1 and 100.
    After each guess, the user is told whether the guess is too high, too low, or correct.
    The game continues until the user guesses the correct number.
    """
    
    print("🎯 Welcome to the Higher or Lower Game!")
    print("I'm thinking of a number between 1 and 100.")

    # Generate a random secret number between 1 and 100
    secret_number = random.randint(1, 100)

    attempts = 0  # Track how many guesses the player makes

    while True:
        try:
            # Take user input and convert to integer
            guess = int(input("Enter your guess: "))
            attempts += 1  # Increment guess count

            # Compare user's guess with the secret number
            if guess > secret_number:
                print("Too high! Try again.")
            elif guess < secret_number:
                print("Too low! Try again.")
            else:
                print(f"🎉 Correct! You guessed it in {attempts} attempts.")
                break  # Exit loop if correct
        except ValueError:
            # If user enters something that's not an integer
            print("🚫 Please enter a valid number.")

# Run the game
higher_lower_game()
