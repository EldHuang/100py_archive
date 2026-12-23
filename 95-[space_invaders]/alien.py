from turtle import Turtle

from bullet import Bullet

class Alien:
    def __init__(self, x, y):
        self.alien = Turtle()

        self.alien.color("#4feb34")
        self.alien.shape("square")
        self.alien.shapesize(0.5)
        self.alien.penup()

        self.alien.goto(x, y)

        self.x = x
        self.y = y
        self.bullets = []

    def check_active_bullets(self):
        if self.bullets:
            return True
        return False

    def move_x(self, dist:int=5):
        self.alien.goto(self.x + dist, self.y)
        self.x += dist

    def move_y(self):
        self.alien.goto(self.x, self.y - 10)
        self.y -= 10

    def shoot(self):
        new_bullet = Bullet(self.x, self.y - 10, 270)
        self.bullets.append(new_bullet)

    def move_bullet(self):
        for bullet in self.bullets[:]:
            bullet.move()
            if bullet.bullet.ycor() < -240:
                self.bullets.remove(bullet)
                bullet.bullet.hideturtle()