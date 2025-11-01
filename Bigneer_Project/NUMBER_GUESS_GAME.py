import random            #it is python module
while True:
    guessed_number =random.randint(1, 100)
    print(guessed_number)
    if guessed_number <= 50:
        print("The  number is 'less than' 50 ")
    else:
        print("The  number is 'greater than' 50 ")
    life_line = 5
    user_won = False
    while life_line >0:
        user_guessed = int(input("Enter the number that you Guessed on your strategy : "))
        if guessed_number == user_guessed:
            print("Congratulations! You guessed it right")
            user_won = True
            break
        else:
            print("You guessed it incorrect")
            life_line -=1
    if not user_won:
        print(f"The guessed number is {guessed_number}")       
        print("you lose the game")
    while True:
        user_choice = input("enter you want  'play' or 'stop' : ").lower()
        if user_choice == "play":
            break
        elif user_choice == "stop":
            print("thanks for playing !")
            exit()
        else:
            print("Enter valid input")
            
