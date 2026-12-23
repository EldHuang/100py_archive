import art, random



def computer_hit():
    """When the computer needs to hit in a game"""
    global computer_score
    global computer_cards
    global cards

    while computer_score < 17:
        comp_hit = random.choice(cards)
        if comp_hit == 11 and 11+computer_score>21:
            comp_hit = 1
        computer_cards.append(comp_hit)
        computer_score = comp_hit + computer_score

def play_again():
    """Playing the next move in a game"""
    global playing
    global your_score

    again = True
    while again:
        go_again = input("Hit or Stand? H/S >>> ").lower()
        if go_again == "s":
            computer_hit()
            again = False
            playing = False
        elif go_again == "h":
            hit = random.choice(cards)
            if hit == 11 and 11+your_score > 21:
                hit = 1
            your_cards.append(hit)
            your_score = hit + your_score
            print(f"Your Cards: {your_cards}, Current Score: {your_score}")
        else:
            print("Wrong Input. Start Again")

        if your_score > 21 or computer_score > 21:
            again = False
            playing = False




cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
your_cards = []
your_score = 0
computer_cards = []
computer_score = 0
playing = True
playing_blackjack = True

#initiates game
while playing_blackjack:
    play_blackjack = input("Want to play Blackjack? y/n >>> ")
    if play_blackjack == "n":
        playing = False
        playing_blackjack = False

    cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
    your_cards = []
    your_score = 0
    computer_cards = []
    computer_score = 0

    while playing:
        print(art.logo)
        #Sets up your initial cards + score
        for i in range(0,2):
            your_cards.append(random.choice(cards))
            your_score = your_cards[i] + your_score
        print(f"Your Cards: {your_cards}, Current Score: {your_score}")

        #Sets up initial computer cards
        computer_first_card = random.choice(cards)
        computer_cards.append(computer_first_card)
        computer_score += computer_first_card
        print("Computer's First Card: ", *computer_cards, sep="")


        #Player Hit / Stand
        play_again()


    if play_blackjack:
        print(f"\nYour Data:\n    Score: {your_score}\n   Cards: {your_cards}")
        print(f"Computer Data:\n    Score: {computer_score}\n   Cards: {computer_cards}")
        if computer_score > your_score and computer_score <= 21:
            print("\nYou Lost...")
        elif computer_score < your_score and your_score <= 21:
            print("\nYou Won!")
        elif your_score > 21 and computer_score < 21:
            print("\nYou Lost...")
        elif your_score < 21 and computer_score > 21:
            print("\nYou Won!")
        elif your_score == computer_score:
            print("\nIt's a tie!")
        else:
            print("\n404 Error... What Happened?")
    else:
        print("You Should Play!")

print("You Should Play!")