from turtle import Turtle, Screen
import time

from bullet import Bullet

playerScreen = Screen()

can_fire = True

def reset_cooldown():
    global can_fire
    can_fire = True

class Player:
    def __init__(self, x, y):
        self.player = Turtle()
        self.player.penup()
        self.player.shape("turtle")
        self.player.color("yellow")
        self.player.seth(90)

        self.player.goto(x, y)

        self.x = x
        self.y = y
        self.bullets = []

    def move_left(self):
        if self.player.xcor() > -240:
            self.player.goto(self.player.xcor() - 10, self.y)
        playerScreen.update()

    def move_right(self):
        if self.player.xcor() < 235:
            self.player.goto(self.player.xcor() + 10, self.y)
        playerScreen.update()

    def check_active_bullets(self):
        if self.bullets:
            return True
        return False

    def init_bullet(self):
        global can_fire

        # Check if bullet can fire
        if not can_fire:
            return
        can_fire = False

        new_bullet = Bullet(self.player.xcor(), self.player.ycor() + 30, 90)
        self.bullets.append(new_bullet)
        playerScreen.update()

        playerScreen.ontimer(reset_cooldown, 250)

    def move_bullet(self):
        for bullet in self.bullets[:]:
            bullet.move()
            if bullet.bullet.ycor() > 260:
                bullet.bullet.hideturtle()
                self.bullets.remove(bullet)