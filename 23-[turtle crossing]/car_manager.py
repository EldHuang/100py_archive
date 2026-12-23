from turtle import Turtle
import random

COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]


class Car:
    def __init__(self):
        self.all_cars = []


    def create_car(self):
        new_car = Turtle("square")
        new_car.penup()
        new_car.color(random.choice(COLORS))
        new_car.shapesize(1, 2)
        new_car.setheading(180)
        y_coord = random.randint(-240, 250)
        new_car.goto(210, y_coord)
        self.all_cars.append(new_car)

    def move_cars(self, level):
        for car in self.all_cars:
            car.forward(0.5+level*0.5)