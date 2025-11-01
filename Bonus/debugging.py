# ======================= DEBUGGING NOTES =========================
# 🔍 WHAT IS DEBUGGING?
# Debugging is the process of finding and fixing errors (bugs) in the code
# so that it runs correctly and gives the expected output.

# 🛠️ STEPS TO DEBUG:
# 1. Observe what’s going wrong (wrong output, crash, infinite loop, etc.)
# 2. Read error messages and note the line number and type of error.
# 3. Use print() statements to check the value of variables at each stage.
# 4. Check logic, indentation, loop conditions, data types, etc.
# 5. Remove or comment unnecessary code blocks.
# 6. Test after every fix to see if the issue is resolved.

# 💡 TIPS:
# - Be patient and test in small parts (divide and conquer).
# - Keep code clean and use proper variable names.
# - Use comments to describe tricky logic for future reference.

# 🧪 TOOLS:
# Use Python's built-in debugger (pdb) if needed:
# Example:
#     import pdb; pdb.set_trace()  # Pauses execution for debugging

# ✅ After fixing a bug:
# 1. Retest all major parts of the program.
# 2. Make sure no new bugs were introduced.
# 3. Clean up test prints and leave helpful comments.

# ===============================================================

# ----------------->>>>>  EXAMPLE<<<<<---------------------

# QUESTIO ERROR IN THIS CODE

import random

while True:
    guessed_number = random.randint(1, 100)
    print(guessed_number)  # Remove this line later to hide the number in real gameplay

    user_guess = int(input("Guess the number between 1 and 100: "))

    if user_guess == guessed_number:
        print("🎉 Correct guess!")
    else:
        print("❌ Wrong guess!")

    user_choice = input("Enter you want  'play' or 'stop' : ")
    if user_choice == "play":
        continue
    elif user_choice == "stop":
        print("Thanks for playing!")
        break
    else:
        print("Enter valid input")


# Debugging This Code
# Problem 1: Even if user types an invalid option, the loop continues.
# Problem 2: The guessed number is shown (for debugging), but should be hidden in final version.
# Problem 3: Input validation can be added for non-integer guesses.

"""
🎯 Number Guessing Game
This game generates a random number between 1 and 100.
The user has to guess the number. If correct, they win!
The game continues until the user chooses to stop.
"""

import random

while True:
    guessed_number = random.randint(1, 100)
    # print(guessed_number)  # DEBUG: Remove this line in production to hide the answer

    # 🧪 Input validation for non-integer input
    try:
        user_guess = int(input("Guess the number between 1 and 100: "))
    except ValueError:
        print("❌ Please enter a valid integer.")
        continue  # Restart loop if invalid input

    # ✅ Check guess
    if user_guess == guessed_number:
        print("🎉 Correct guess!")
    else:
        print(f"❌ Wrong guess! The correct number was {guessed_number}")

    # 🔁 Ask user if they want to continue
    user_choice = input("Enter 'play' to continue or 'stop' to exit: ").strip().lower()
    
    if user_choice == "play":
        continue  # Go back to start of loop
    elif user_choice == "stop":
        print("Thanks for playing! 👋")
        break  # Exit the game
    else:
        print("⚠️ Invalid input. Exiting game for safety.")
        break  # Stop loop if invalid input


# ======================= DEBUGGING REFERENCE =========================
# ❗COMMON BUGS IN NUMBER GUESSING GAME:
# - User enters invalid input (like text instead of number) → fix with try-except
# - User sees the guessed number → hide print line before final version
# - User input like "Play" or " PLAY" → use .strip().lower() to handle cases

# ✅ FIX TIPS:
# - Use try-except to handle wrong input types
# - Add .strip().lower() to normalize input
# - Avoid infinite loop by putting safe conditions or fallback

# 🧠 TIP FOR LATER:
# Always remove debugging prints (like the correct number) before final version.
# Keep testing small parts before adding new features.
# ====================================================================
