from turtle import Screen, Turtle
from paddles import Paddles
from ball import Ball
from screen import TurtleScreen
from scoreboard import Scoreboard

def game_over():
    global game_is_on
    if scoreboardLeft.score == scoreboardExtra.rounds or scoreboardRight.score == scoreboardExtra.rounds:
        scoreboardExtra.game_over()

        turtle.color("white")
        turtle.goto(0, -20)
        turtle.hideturtle()
        if scoreboardRight.score > scoreboardLeft.score:
            turtle.write(f"{scoreboardExtra.player2Name} Won!", align="center", font=("Mecanorma’s Blippo", 40, "bold"))
        else:
            turtle.write(f"{scoreboardExtra.player1Name} Won!", align="center", font=("Mecanorma’s Blippo", 40, "bold"))
        
        game_is_on = False

screen = Screen()
turtle = Turtle()
screen.title("My Pong Game")
screen.setup(width=1000, height=600)
screen.bgcolor("black")

turtleScreen = TurtleScreen()

game_is_on = True


scoreboardLeft = Scoreboard()
scoreboardRight = Scoreboard()
scoreboardExtra = Scoreboard()
scoreboardExtra.names()

paddle1 = Paddles(1)
paddle2 = Paddles(2)
ball = Ball()


while game_is_on:
    scoreboardLeft.setup("left")
    scoreboardRight.setup("right")
    ball.paddle_wall()

    # IF AT EDGE OF SCREEN (LEFT RIGHT)
    if ball.xcor() == 455:
        # CHECKS IF HIT PADDLE Y COORDS
        if (ball.ycor() < paddle1.ycor() + 40) and (ball.ycor() > paddle1.ycor() - 40):
            ball.top_bottom_wall()
        else:
            scoreboardLeft.add_score()
            
            game_over()

            ball.reset_ball()

    if ball.xcor() == -465:
        if (ball.ycor() < paddle2.ycor() + 40) and (ball.ycor() > paddle2.ycor() - 40):
            ball.top_bottom_wall()
        else:
            scoreboardRight.add_score()

            game_over()

            ball.reset_ball()

print("Game Over")
screen.exitonclick()