import random
print("\nWELCOME TO HANGMAN GAME\n")

hangman_logo = '''
 _                                             
| |                                            
| |__   __ _ _ __   __ _ _ __ ___   __ _ _ __  
| '_ \ / _` | '_ \ / _` | '_ ` _ \ / _` | '_ \ 
| | | | (_| | | | | (_| | | | | | | (_| | | | |
|_| |_|\__,_|_| |_|\__, |_| |_| |_|\__,_|_| |_|
                    __/ |                      
                   |___/                       
'''
print(hangman_logo)

game_over_ = r'''
   _____                         ____                 
  / ____|                       / __ \                
 | |  __  __ _ _ __ ___   ___  | |  | |_   _____ _ __ 
 | | |_ |/ _` | '_ ` _ \ / _ \ | |  | \ \ / / _ \ '__|
 | |__| | (_| | | | | | |  __/ | |__| |\ V /  __/ |   
  \_____|\__,_|_| |_| |_|\___|  \____/  \_/ \___|_|   
'''

hangman_stages = [
    # Stage 0: final state (0 lives left)
    '''
     +---+
     |   |
     O   |
    /|\  |
    / \  |
         |
    =========
    ''',
    # Stage 1: 1 life left
    '''
     +---+
     |   |
     O   |
    /|\  |
    /    |
         |
    =========
    ''',
    # Stage 2: 2 lives left
    '''
     +---+
     |   |
     O   |
    /|\  |
         |
         |
    =========
    ''',
    # Stage 3: 3 lives left
    '''
     +---+
     |   |
     O   |
    /|   |
         |
         |
    =========
    ''',
    # Stage 4: 4 lives left
    '''
     +---+
     |   |
     O   |
     |   |
         |
         |
    =========
    ''',
    # Stage 5: 5 lives left
    '''
     +---+
     |   |
     O   |
         |
         |
         |
    =========
    ''',
    # Stage 6: full lives (initial state)
    '''
     +---+
     |   |
         |
         |
         |
         |
    =========
    '''
]

# 📘 HANGMAN: LOADING EASY WORDS FROM A FILE

# Step 1: Open the text file containing easy/common words
# 'with' ensures the file is automatically closed after reading
with open(r"D:\PYTHON_COURSE\day7\easy_words.txt") as f:
               # Step 2: Read each line from the file, strip newline and whitespace
               # This creates a clean list of words
    easy_words = [line.strip() for line in f]
               # Step 3: Pick a random word from the list for the game
               # random.choice() selects one item from the list
               
chosen_word = random.choice(easy_words).lower()
# Step 4: (Optional) Print the selected word for testing

placeholder = "_" * len(chosen_word)
print(placeholder)

correct_letter = []
Life_line = 6  
game_over = True

while game_over:
    user_guess = input("\nEnter a letter: ").lower()

    if len(user_guess) == 1:

        if user_guess in correct_letter:
            print("You already guessed that letter.")
            continue

        if user_guess in chosen_word:
            correct_letter.append(user_guess)
            print(" Good guess!")
        else:
            Life_line -= 1
            print(f"Wrong guess! Remaining lives: {Life_line}")
            print(hangman_stages[Life_line])
    
        display = ""
        for letter in chosen_word:
            if letter in correct_letter:
                display += letter
            else:
                display += "_"

        print("Word:", display)

        #  YOU Win 
        if "_" not in display:
            print("\n You Win")
            print(game_over_)
            game_over = False

        #  YOU Lose 
        elif Life_line == 0:
            print("\n  You Lose")
            print("The word was:", chosen_word)
            print(game_over_)
            game_over = False
    else:
        print("Please enter only one alphabet as a time")
        continue




