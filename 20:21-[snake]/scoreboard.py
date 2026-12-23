from turtle import Turtle

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.score = 0
        self.goto(0, 260)
        self.hideturtle()
        self.color("white")
        self.write(f"Score: {self.score}", align="center", font=("Courier", 30, "bold"))

    def add_score(self, food_color):
        if food_color == "#79B881":
            self.score += 1
        elif food_color == "#FDFD96":
            self.score += 2
        elif food_color == "#5FA8D3":
            self.score += 3
        elif food_color == "#C3B1E1":
            self.score += 4

        self.color("white")
        self.write(f"Score: {self.score}", align="center", font=("Courier", 30, "bold"))

    def game_over(self):
        self.home()
        self.write(f"Game Over :(", align="center", font=("Courier", 30, "bold"))