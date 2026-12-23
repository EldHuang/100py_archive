import time, random
from turtle import Screen
from player import Player
from car_manager import Car
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(False)

game_is_on = True
number = 0
divisible_num = 50
level = 1


car = Car()
player = Player()
scoreboard = Scoreboard()

while game_is_on:
    number += 1
    if number % divisible_num == 0:
        car.create_car()
    car.move_cars(level)

    for eachCar in car.all_cars:
        if -10 < eachCar.xcor() < 10:
            if (0 < eachCar.ycor() - player.ycor() < 25) or (0 < player.ycor() - eachCar.ycor() < 25):
                game_is_on = False

    if player.ycor() >= 300:
        divisible_num -= 1
        scoreboard.add_score()
        player.reset()

    time.sleep(0.01)
    screen.update()

screen.clearscreen()
scoreboard.game_over()

screen.exitonclick()