from turtle import Turtle
import random

COLORS = [
    "#79B881",  # pastel green
    "#FDFD96",  # pastel yellow
    "#5FA8D3",  # pastel blue
    "#C3B1E1",  # pastel lavender
]

class Food(Turtle):
    def __init__(self):
        super().__init__()
        self.randomColor = ""
        self.random_number = 0
        self.pick_color()
        self.shape("circle")
        self.penup()
        self.shapesize(stretch_len=0.5, stretch_wid=0.5)
        self.color(self.randomColor)
        self.speed("fastest")
        self.refresh()

    def pick_color(self):
        self.random_number = random.randint(1, 101)
        if 1 <= self.random_number <= 50:
            self.randomColor = COLORS[0]
        elif 51 <= self.random_number <= 80:
            self.randomColor = COLORS[1]
        elif 81 <= self.random_number <= 95:
            self.randomColor = COLORS[2]
        elif 96 <= self.random_number <= 100:
            self.randomColor = COLORS[3]

    def refresh(self):
        random_x = random.randint(-280, 280)
        random_y = random.randint(-280, 260)
        self.pick_color()
        self.color(self.randomColor)
        self.goto(random_x, random_y)