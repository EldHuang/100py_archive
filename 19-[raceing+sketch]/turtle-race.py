from turtle import Turtle, Screen
import random as rand

screen = Screen()
screen.setup(width=500, height=400)
play_again = True
money = 0

colors = ["red", "orange", "yellow", "green", "blue", "purple"]
# CLEAR PREVIOUS TURTLES

while play_again:
    user = screen.textinput(title="Make Your Turtle Bet", prompt="Which Turtle Will Win?").lower()
    bet_amount = int(screen.textinput(title="Make Your $$$", prompt="How Much Are You Betting?"))
    start_y_coord = -140
    turtles = []
    race_is_on = False
    turtle_color_won = ""

    for create_turtle in range(0,6):
        turtles.append(Turtle(shape="turtle"))
        turtles[create_turtle].color(colors[create_turtle])
        turtles[create_turtle].penup()
        turtles[create_turtle].goto(-230, start_y_coord)
        start_y_coord += 60
        turtles[create_turtle].speed("fastest")

    if user:
        race_is_on = True

    while race_is_on:
        for each_turtle in range(0, 6):
            turtles[each_turtle].forward(rand.randint(0, 10))
            if turtles[each_turtle].xcor() >= 250:
                print(f"The {turtles[each_turtle].color()[0]} turtle won!")
                race_is_on = False
                turtle_color_won = turtles[each_turtle].color()[0]

    if turtle_color_won == user:
        print(f"You won! You guessed right! The {turtle_color_won} did win!!!")
        money += bet_amount * 2
    else:
        print("You Lost :(")
        money -= bet_amount

    again = screen.textinput(title="Play Again?", prompt="Play Again? Y/N ").lower()
    if again == "y":
        play_again = True
    else:
        play_again = False
    print(money)
    screen.clearscreen()

screen.exitonclick()