from turtle import Turtle
import time, random

class Ball(Turtle):
    def __init__(self):
        super().__init__()
        self.reset_ball()
        self.ballSpeed = 1
        self.touching_player_wall = False
        self.previous_player_wall_touching = 0
        self.player_wall_touching = random.choice([-465, 455])
        time.sleep(1)

    def reset_ball(self):
        self.hideturtle()
        self.home()
        self.showturtle()
        self.shape("square")
        self.ballSpeed = 1
        self.speed(self.ballSpeed)
        self.penup()
        self.shapesize(0.5)
        self.color("white")
        self.touching_player_wall = False
        self.previous_player_wall_touching = 0
        time.sleep(1)


    def paddle_wall(self):
        if self.previous_player_wall_touching == -465:
            self.player_wall_touching = 455
        else:
            self.player_wall_touching = -465

        self.goto(self.player_wall_touching, random.randint(-300, 300))
        self.previous_player_wall_touching = self.player_wall_touching
        self.touching_player_wall = True

    def top_bottom_wall(self):
        self.goto(random.randint(-430, 430), random.choice([-280, 280]))
        self.ballSpeed += 0.0025
        self.speed(self.ballSpeed)
        self.touching_player_wall = False