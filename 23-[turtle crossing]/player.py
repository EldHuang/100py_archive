from turtle import Turtle, Screen

STARTING_POSITION = (0, -270)
MOVE_DISTANCE = 10
FINISH_LINE_Y = 280


class Player(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.setheading(90)
        self.shape("turtle")
        self.goto(STARTING_POSITION)
        self.screen = Screen()
        self.screen.listen()
        self.screen.onkey(self.move, "Up")

    def move(self):
        self.forward(10)

    def reset(self):
        self.teleport(x=0,y=-270)