import random
import moves

print("Welcome to Rock, Paper, Scissors!")
print("R is for Rock \nP for Paper \nS for Scissors")
your_move = input("\nYour Move. Rock, Paper or Scissors >>> ").upper()

options = ["rock", "paper", "scissor"]

computer_move = options[random.randint(0,2)]

if your_move == "R" and computer_move == "rock":
    print("\n\nYour Move: \n" + moves.rock)
    print("Computer Move: \n " + moves.rock)
    print("It's a tie!!!")
elif your_move == "R" and computer_move == "paper":
    print("\n\nYour Move: \n" + moves.rock)
    print("Computer Move: \n " + moves.paper)
    print("Computer won!!!")
elif your_move == "R" and computer_move == "scissors":
    print("\n\nYour Move: \n" + moves.rock)
    print("Computer Move: \n " + moves.scissors)
    print("You won!!!")

elif your_move == "P" and computer_move == "paper":
    print("\n\nYour Move: \n" + moves.paper)
    print("Computer Move: \n " + moves.paper)
    print("It's a tie!!!")
elif your_move == "P" and computer_move == "rock":
    print("\n\nYour Move: \n" + moves.paper)
    print("Computer Move: \n " + moves.rock)
    print("You won!!!")
elif your_move == "P" and computer_move == "scissors":
    print("\n\nYour Move: \n" + moves.paper)
    print("Computer Move: \n " + moves.scissors)
    print("Computer won!!!")

elif your_move == "S" and computer_move == "scissors":
    print("\n\nYour Move: \n" + moves.scissors)
    print("Computer Move: \n " + moves.scissors)
    print("It's a tie!!!")
elif your_move == "S" and computer_move == "rock":
    print("\n\nYour Move: \n" + moves.scissors)
    print("Computer Move: \n " + moves.rock)
    print("Computer won!!!")
elif your_move == "S" and computer_move == "paper":
    print("\n\nYour Move: \n" + moves.scissors)
    print("Computer Move: \n " + moves.paper)
    print("You won!!!")

else:
    print("That's an invalid input! Try again!")