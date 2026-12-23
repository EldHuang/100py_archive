import art, random

def play():
    global tries, guessing_number
    playing = True
    while playing:
        print(f"You have {tries} left")
        if tries > 0:
            player_guess = int(input("What is your guess? >>> "))
            if player_guess > guessing_number:
                print("Too high. Guess Lower")
                tries -= 1
            elif player_guess < guessing_number:
                print("Too Low. Guess Higher")
                tries -= 1
            elif player_guess == guessing_number:
                print("You Guessed the Number!")
                playing = False
        else:
            print("Game Over! You Died...")

print(art.logo)

tries = 10
guessing_number = random.randint(1,101)

print("Welcome to the Number Guessing Game!")
print("I'm thinking of a number between 1 and 100")
difficulty = input("Choose a Difficulty 'easy' or 'hard'? >>> ")

if difficulty == 'easy':
    print("You have 10 Guesses")
    tries = 10
    play()
elif difficulty == 'hard':
    print("You have 5 Guesses")
    tries = 5
    play()
else:
    print("Wrong Input. Try Again")