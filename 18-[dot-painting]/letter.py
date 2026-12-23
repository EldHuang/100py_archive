from turtle import Turtle, Screen

turtle = Turtle()
turtle.shape("turtle")
turtle.speed("slowest")

# Circle Height: 115 units
# Letter Height: 250 units

def circle(n):
    for i in range(0,n):
        turtle.forward(1)
        turtle.right(1)
def reset():
    turtle.penup()
    turtle.left(90)
    turtle.forward(20)
    turtle.left(90)
    turtle.forward(250)
    turtle.right(180)
    turtle.pendown()
def a():
    circle(450)
    turtle.forward(57.29577951)
    turtle.penup()
def b():
    reset()
    turtle.forward(250)
    turtle.right(180)
    turtle.forward(115)
    turtle.right(90)
    turtle.penup()
    turtle.forward(57.2)
    turtle.pendown()
    circle(360)

a()
b()

def h():
    right = [90, 180, 90, 90, 180]
    forward = [100, 50, 50, 50, 100]
    for i in range(0, 5):
        turtle.right(right[i])
        turtle.forward(forward[i])


# EXIT ON CLICK
# SCREEN SIZE = 400W, 300H
screen = Screen()
screen.exitonclick()