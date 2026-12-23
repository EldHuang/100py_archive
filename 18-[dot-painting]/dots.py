import colorgram
from turtle import Turtle, Screen, colormode
import random as rand

global color_list
colors = colorgram.extract("image.jpg", 40)
color_list = []
for color in colors:
    color_list.append((color.rgb.r, color.rgb.g, color.rgb.b))

turtle = Turtle()
screen = Screen()
turtle.penup()
colormode(255)
y = -150
distance = 40
turtle.goto(-200, y)
turtle.pendown()
turtle.speed("fastest")

for next_row in range(0, 10):
    for row in range(0, 10):
        turtle.pendown()
        turtle.color(rand.choice(color_list))
        turtle.begin_fill()
        turtle.circle(10)
        turtle.end_fill()
        turtle.penup()
        turtle.forward(distance)
    y += distance
    turtle.goto(-200, y)

turtle.hideturtle()



screen.exitonclick()