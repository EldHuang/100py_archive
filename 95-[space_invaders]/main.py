from turtle import Screen, Turtle
import random

from player import Player
from alien import Alien

# ==== Screen setup ==== #

screen = Screen()

screen.screensize(500, 500)
screen.setup(510, 510)
screen.bgcolor("#000000")

game_on = True

# ==== Player Init ==== #

player = Player(0, -200)
score = 0

# ==== Writer Init ==== #

writer = Turtle()
writer.color("white")
writer.hideturtle()
writer.penup()
writer.goto(0, 0)

scoreKeeper = Turtle()
scoreKeeper.color("white")
scoreKeeper.hideturtle()
scoreKeeper.penup()
scoreKeeper.goto(-240, 230)

# ==== Alien Functions ==== #

alien_x: int = -225
alien_y: int = 225
ALIEN_SPACING = 22

aliens = []

# Make Aliens
screen.tracer(0)

for alien_row in range(0, 5):
    for alien_col in range(0, 10):
        aliens.append(Alien(alien_x, alien_y))
        alien_x += ALIEN_SPACING

    alien_y -= ALIEN_SPACING
    alien_x = -225

screen.update()

# ==== Update Loops ==== #

MOVE_DIST = 10
MAX_STEPS = int(250 / MOVE_DIST)

dist = MOVE_DIST
curr_steps = 0

def update_aliens():
    if not game_on: return

    global dist, curr_steps

    if curr_steps < MAX_STEPS:
        for alien in aliens:
            alien.move_x(dist)
        curr_steps += 1
    else:
        dist = -dist
        curr_steps = 0
        for alien in aliens:
            alien.move_y()

    screen.update()

    screen.ontimer(update_aliens, 1000)

def update_bullet():
    if not game_on: return

    player.move_bullet()
    screen.update()
    screen.ontimer(update_bullet, 16)

def check_collisions_bullet_alien():
    global score

    if not game_on: return

    if player.check_active_bullets():
        for alien in aliens[:]:
            for bullet in player.bullets[:]:
                # Check if coords are same
                bullet_x = bullet.bullet.xcor()
                bullet_y = bullet.bullet.ycor()
                alien_xcor = alien.alien.xcor()
                alien_ycor = alien.alien.ycor()

                if alien_xcor - 6 < bullet_x < alien_xcor + 6:
                    if alien_ycor - 6 < bullet_y < alien_ycor + 6:
                        player.bullets.remove(bullet)
                        bullet.bullet.hideturtle()

                        aliens.remove(alien)
                        alien.alien.hideturtle()

                        for bullet in alien.bullets:
                            bullet.bullet.hideturtle()
                        alien.bullets.clear()

                        score += 1
                        write_score()

    screen.ontimer(check_collisions_bullet_alien, 1)

def alien_shoot():
    if not game_on: return

    global rand_alien

    rand_alien = random.choice(aliens)
    rand_alien.shoot()

    screen.ontimer(alien_shoot, 750)

def alien_move_bullet():
    if not game_on: return

    global rand_alien

    for alien in aliens:
        alien.move_bullet()
    screen.ontimer(alien_move_bullet, 16)

def check_collision_bullet_player():
    global game_on

    if not game_on: return

    for alien in aliens:
        if alien.check_active_bullets():
            player_x = player.player.xcor()
            player_y = player.player.ycor()

            for bullet in alien.bullets[:]:
                bullet_x = bullet.bullet.xcor()
                bullet_y = bullet.bullet.ycor()

                if bullet_x - 5 < player_x < bullet_x + 5:
                    if bullet_y - 5 < player_y < bullet_y + 5:
                        alien.bullets.remove(bullet)
                        bullet.bullet.hideturtle()

                        game_over()
    screen.ontimer(check_collision_bullet_player, 10)


def game_over():
    global game_on, writer
    game_on = False

    writer.write("GAME OVER", align="center", font=("Courier", 24, "bold"))

    # Unbind all active keys
    screen.onkey(None, "space")

    screen.onkey(None, "Left")
    screen.onkey(None, "a")
    screen.onkey(None, "A")

    screen.onkey(None, "Right")
    screen.onkey(None, "d")
    screen.onkey(None, "D")

def write_score():
    global scoreKeeper

    scoreKeeper.clear()
    scoreKeeper.write(f"Score: {score}", font=("Courier", 12, "bold"))

# ==== Event Listeners ==== #

screen.listen()
screen.onkey(player.init_bullet, "space")

screen.onkey(player.move_left, "Left")
screen.onkey(player.move_left, "a")
screen.onkey(player.move_left, "A")

screen.onkey(player.move_right, "Right")
screen.onkey(player.move_right, "d")
screen.onkey(player.move_right, "D")

# ==== Run Screen ==== #

write_score()

update_aliens()
update_bullet()

check_collisions_bullet_alien()
check_collision_bullet_player()

alien_shoot()
alien_move_bullet()

screen.mainloop()