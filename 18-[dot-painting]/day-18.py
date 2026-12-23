from turtle import Turtle, Screen
import random as rand

turtle = Turtle()
screen = Screen()
turtle.speed("fastest")

# COLOR CHANGE
def change_color():
    R = rand.random()
    B = rand.random()
    G = rand.random()

    turtle.color(R, G, B)

# SQUARE
def square(size):
    for i in range(0, 4):
        turtle.forward(size)
        turtle.right(90)

# DASHED LINE
def dashed_line():
    for i in range(0, 10):
        turtle.forward(10)
        turtle.penup()
        turtle.forward(10)
        turtle.pendown()

# SHAPES
def shapes(n_sides, forward_distance):
    for i in range(3, n_sides):
        for sides in range(0, i):
            turtle.pencolor()
            turtle.forward(forward_distance)
            turtle.right(360/i)
        change_color()

# RANDOM WALK
def random_walk():
    turtle.speed("normal")
    turtle.pensize(10)
    for walk in range(0, rand.randint(10, 30)):
        turtle.forward(30)
        turtle.right(rand.choice([0, 90, 180, 270]))
        change_color()

# SPIROGRAPH
def spirograph():
    turtle.speed("fastest")
    change_color()
    for i in range(0, 10):
        shapes(10, 75)
        turtle.right(36)

# CODE ABOVE, EXITONCLICK()
screen.exitonclick()