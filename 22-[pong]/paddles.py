from turtle import Turtle, Screen

class Paddles(Turtle):
    def __init__(self, paddle_number):
        super().__init__()
        self.create_paddle()
        self.screen = Screen()
        self.speed("fastest")

        # Listen Function of Screen
        self.screen.listen()

        # Listen to Key Presses
        self.listen(paddle_number)

        if paddle_number == 1:
            self.goto(x=470,y=0)
            self.showturtle()
        elif paddle_number == 2:
            self.goto(x=-480,y=0)
            self.showturtle()

    def create_paddle(self):
        self.hideturtle()
        self.color("white")
        self.penup()
        self.shape("square")
        self.shapesize(stretch_wid=1, stretch_len=4)
        self.setheading(90)

    def up(self):
        self.forward(30)

    def down(self):
        self.backward(30)

    def listen(self, paddle_number):
        if paddle_number == 1:
            self.screen.onkey(self.up, "Up")
            self.screen.onkey(self.down, "Down")
        elif paddle_number == 2:
            self.screen.onkey(self.up, "w")
            self.screen.onkey(self.down, "s")