from turtle import Turtle

FONT = ("Courier", 24, "normal")

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.penup()
        self.hideturtle()
        self.goto(-220, 250)
        self.add_score()


    def add_score(self):
        self.clear()
        self.write(f"Score: {self.score}", align="center", font=FONT)
        self.score += 1

    def game_over(self):
        self.goto(0, 20)
        self.write("GAME OVER", align="center", font=FONT)
        self.goto(0, -20)
        self.write(f"FINAL SCORE: {self.score}", align="center", font=FONT)
