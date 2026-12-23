import turtle
from turtle import Turtle

class TurtleScreen(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.center_line()

    def center_line(self):
        self.hideturtle()
        self.penup()
        self.setheading(270)
        self.pensize(10)
        self.goto(2.5, 290)
        self.speed("fastest")

        for i in range(0, 23):
            self.fillcolor("white")
            self.begin_fill()
            self.setheading(270)
            self.forward(10)
            self.right(90)
            self.forward(5)
            self.right(90)
            self.forward(10)
            self.right(90)
            self.forward(5)
            self.end_fill()
            self.setheading(270)
            self.forward(25)