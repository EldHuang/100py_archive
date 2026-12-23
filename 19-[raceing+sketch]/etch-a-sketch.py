from turtle import Turtle, Screen

turtle = Turtle()
screen = Screen()
screen.listen()

def forward():
    turtle.forward(10)
def right():
    turtle.right(3)
def left():
    turtle.left(3)
def clear():
    turtle.clear()
    turtle.penup()
    turtle.goto(0, 0)
    turtle.pendown()

screen.onkey(key="w", fun=forward)
screen.onkey(key="a", fun=left)
screen.onkey(key="d", fun=right)
screen.onkey(key="c", fun=clear)

screen.exitonclick()