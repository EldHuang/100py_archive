from turtle import Turtle, Screen

class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.color("white")
        self.penup()
        self.screen = Screen()
        self.rounds = 0
        self.player1Name = ""
        self.player2Name = ""
        self.score = 0
        self.hideturtle()

    def setup(self, side):
        if side == "left":
            self.goto(-75, 240)
        if side == "right":
            self.goto(75, 240)
        self.write(self.score, align="center", font=("Mecanorma’s Blippo", 40, "bold"))

    def add_score(self):
        self.clear()
        self.score += 1
        self.write(self.score, align="center", font=("Mecanorma’s Blippo", 40, "bold"))

    def names(self):
        self.rounds = self.screen.numinput("Number of Rounds", "Number of Rounds? ")
        self.player1Name = self.screen.textinput("Player 1 Name", "Left Side Player Name >>> ")
        self.player2Name = self.screen.textinput("Player 2 Name", "Right Side Player Name >>> ")

    def game_over(self):
        self.goto(0, 50)
        self.write("Game Over", align="center", font=("Mecanorma’s Blippo", 40, "bold"))
        self.goto(0, -10)