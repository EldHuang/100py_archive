from turtle import Turtle

MOVE_SPEED: int = 5

class Bullet:
    def __init__(self, x, y, heading):
        self.bullet = Turtle()
        self.bullet.color("blue")
        self.bullet.penup()

        self.bullet.seth(heading)

        self.bullet.shape("square")
        self.bullet.shapesize(stretch_wid=0.1, stretch_len=0.75)

        self.bullet.goto(x, y)

    def move(self):
        self.bullet.forward(MOVE_SPEED)